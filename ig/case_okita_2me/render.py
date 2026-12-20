import sys
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':1080,'height':1350})
    for name in sys.argv[1:]:
        pg.goto(f'file:///home/claude/igcase/{name}.html');pg.wait_for_timeout(800)
        for i,el in enumerate(pg.locator('.o').all()):
            el.screenshot(path=f'/home/claude/igcase/out/{name}_{i+1}.jpg',type='jpeg',quality=92)
        # overflow check
        print(name,pg.evaluate("[...document.querySelectorAll('.o *')].filter(e=>{const r=e.getBoundingClientRect(),o=e.closest('.o').getBoundingClientRect();return r.right>o.right+1||r.bottom>o.bottom+1}).map(e=>e.closest('.o').id+':'+e.className+':'+e.textContent.slice(0,15)).slice(0,10)"))
    b.close()
