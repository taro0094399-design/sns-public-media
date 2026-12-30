import subprocess
from playwright.sync_api import sync_playwright
FPS=30;D=14.5
ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-framerate',str(FPS),'-c:v','mjpeg','-i','-','-f','lavfi','-i','anullsrc=r=48000:cl=stereo','-shortest','-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-r',str(FPS),'-c:a','aac','-b:a','128k','-movflags','+faststart','reel_tmp.mp4'],stdin=subprocess.PIPE)
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':1080,'height':1920})
    pg.goto('file:///home/claude/reel1/reel.html');pg.wait_for_timeout(800)
    for i in range(round(FPS*D)):
        pg.evaluate(f'render({i/FPS})')
        ff.stdin.write(pg.screenshot(type='jpeg',quality=92))
    pg.evaluate('render(1.2)');pg.screenshot(path='reel1_cover.jpg',type='jpeg',quality=92)
    b.close()
ff.stdin.close();print('ffmpeg',ff.wait())
