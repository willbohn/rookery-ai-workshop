"""Film real game viewport frames while clicking its ordinary controls. Requires playwright, Chromium and FFmpeg."""
import shutil, subprocess, time
from pathlib import Path
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[1]; media=root/'deck/media'; media.mkdir(exist_ok=True)
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path=shutil.which('chromium'))
    page=browser.new_page(viewport={'width':400,'height':720},offline=True)
    page.goto((root/'Rookery.html').as_uri())
    for case,n,expect in [('original',0,5),('moved',0,3),('moved',1,5),('tired',0,1)]:
        page.click('#setup');page.select_option('#rules',case);page.select_option('#profile',str(n));page.click('#start')
        movie=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-framerate','10','-i','-','-c:v','libx264','-pix_fmt','yuv420p','-crf','22','-movflags','+faststart',str(media/f'{case}-{n}.mp4')],stdin=subprocess.PIPE)
        def hold(frames):
            for _ in range(frames):
                t=time.monotonic();movie.stdin.write(page.screenshot(type='png'));time.sleep(max(0,.1-(time.monotonic()-t)))
        try:
            hold(8); i=0
            while i<5:
                page.click(f'[data-site="{i}"]');hold(11 if i<2 else 15)
                if page.locator('#act').is_disabled():break
                page.click('#act');i+=1;hold(6)
            hold(16);assert i==expect,(case,n,i)
        finally:
            movie.stdin.close();assert movie.wait()==0
        print('recorded',case,n,i,flush=True)
    browser.close()
