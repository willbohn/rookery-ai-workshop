"""Exercise the single downloaded deck with network disabled and no sibling assets."""
import shutil,tempfile
from pathlib import Path
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[1]
with tempfile.TemporaryDirectory() as tmp, sync_playwright() as p:
    f=Path(shutil.copy(root/'Present-Rookery.html',tmp))
    # The embedded H.264 recordings need a browser with codec support.
    b=p.chromium.launch(executable_path=shutil.which('google-chrome') or shutil.which('chromium'))
    page=b.new_page(viewport={'width':1440,'height':810},offline=True);errors=[];net=[]
    scenes = {2:'Open the supply chest',8:'Blocked · missing incubator',9:'Light the incubator',12:'Blocked · missing energy'}
    page.on('pageerror',lambda e:errors.append(str(e)));page.on('request',lambda q:net.append(q.url) if q.url.startswith(('https:','http:')) else None);page.goto(f.as_uri());total=page.locator('section').count(); clips=set()
    for i in range(1,total+1):
        s=page.locator('section.on');assert s.get_attribute('id')==f's{i}'
        for v in s.locator('video').all():
            v.evaluate('v=>v.play()');page.wait_for_function('(k)=>[...document.querySelectorAll("section.on video")].some(v=>v.dataset.clip===k&&v.videoWidth>0&&v.currentTime>0)',arg=v.get_attribute('data-clip'));clips.add(v.get_attribute('data-clip'))
        assert s.locator('.try').count() == int(i in scenes), f'Unexpected scene count on slide {i}'
        if i in scenes:
            s.locator('.try').click();g=page.frame_locator('iframe');button=g.locator('#act');button.wait_for()
            assert button.inner_text()==scenes[i],(i,button.inner_text())
            if i==9:button.click();assert 'Register the hatchling'==g.locator('#title').inner_text()
            page.click('#closeGame')
        if i<total:page.keyboard.press('ArrowRight')
    assert total==18 and len(clips)==7 and not errors and not net,(total,clips,errors,net);print('All 18 slides, seven decoded clips, four playable scenes, offline; no external requests or page errors.');b.close()
