import sys,json,os
from playwright.sync_api import sync_playwright
FC=open('/home/claude/igcase/fonts.css').read()
def setup(pg):
    pg.route('**/fonts.googleapis.com/**',lambda r:r.fulfill(status=200,content_type='text/css',body=FC))
    pg.route('**/fonts.gstatic.com/**',lambda r:r.abort())
    def ff(r):
        p='/tmp/fnt/'+r.request.url.split('/__fnt/',1)[1]
        r.fulfill(path=p,content_type='font/woff2',headers={'Access-Control-Allow-Origin':'*'})
    pg.route('**/__fnt/**',ff)
    pg.route('**/googletagmanager.com/**',lambda r:r.abort())
    pg.route('**/www.google.com/maps/**',lambda r:r.abort())
def run(jobs):
    with sync_playwright() as p:
        b=p.chromium.launch()
        for j in jobs:
            ctx=b.new_context(viewport={'width':j['w'],'height':j.get('h',900)},device_scale_factor=j.get('dsf',1),is_mobile=j['w']<600,has_touch=j['w']<600)
            pg=ctx.new_page();setup(pg)
            pg.goto(j['url']);pg.wait_for_timeout(1500)
            if j.get('scroll',True):
                H=pg.evaluate('document.documentElement.scrollHeight')
                for y in range(0,H,500): pg.evaluate(f'window.scrollTo(0,{y})');pg.wait_for_timeout(120)
                pg.evaluate('window.scrollTo(0,0)');pg.wait_for_timeout(800)
            for js in j.get('js',[]): pg.evaluate(js);pg.wait_for_timeout(600)
            if j.get('full'): pg.screenshot(path=j['out'],full_page=True)
            elif j.get('sel'):
                pg.locator(j['sel']).first.scroll_into_view_if_needed();pg.wait_for_timeout(900)
                pg.locator(j['sel']).first.screenshot(path=j['out'])
            else:
                if 'y' in j: pg.evaluate(f"window.scrollTo(0,{j['y']})");pg.wait_for_timeout(900)
                pg.screenshot(path=j['out'])
            print(j['out']);ctx.close()
        b.close()
if __name__=='__main__': run(json.load(open(sys.argv[1])))
