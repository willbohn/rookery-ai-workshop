"""Exercise the single downloaded deck with network disabled and no sibling assets."""
from pathlib import Path
import sys

root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root))
from verify_browser import offline_page

images = {
    1: ['chart.png'],
    2: ['quest3.png', 'quest4.png'],
    3: ['quest4.png', 'moved-0.png'],
    4: ['moved-1.png'],
    7: ['original-1.png'],
    9: ['moved-0.png', 'moved-ready.png'],
    12: ['tired-1.png'],
    18: ['original-0.png'],
}
with offline_page(root / 'Present-Rookery.html', 'deck', viewport={'width':1440,'height':810}) as page:
    scenes = {2:'Open the supply chest',8:'Blocked · missing incubator',9:'Light the incubator',12:'Blocked · missing energy'}
    total = page.locator("section").count()
    clips = set()
    for i in range(1,total+1):
        s=page.locator('section.on');assert s.get_attribute('id')==f's{i}'
        pictures = s.locator('img').all()
        names = [pic.get_attribute('data-img') for pic in pictures]
        assert names == images.get(i, []), f'Slide {i}: expected {images.get(i, [])}, got {names}'
        for pic, name in zip(pictures, names):
            decoded = pic.evaluate("""async img => {
                try { await img.decode(); } catch { return false; }
                return img.complete && img.naturalWidth > 0 && img.naturalHeight > 0;
            }""")
            assert decoded, f'Slide {i}: could not decode {name}'
        for v in s.locator('video').all():
            v.evaluate('v=>v.play()');page.wait_for_function('(k)=>[...document.querySelectorAll("section.on video")].some(v=>v.dataset.clip===k&&v.videoWidth>0&&v.currentTime>0)',arg=v.get_attribute('data-clip'));clips.add(v.get_attribute('data-clip'))
        assert s.locator('.try').count() == int(i in scenes), f'Unexpected scene count on slide {i}'
        if i in scenes:
            s.locator('.try').click();g=page.frame_locator('iframe');button=g.locator('#act');button.wait_for()
            assert button.inner_text()==scenes[i],(i,button.inner_text())
            if i==9:button.click();assert 'Register the hatchling'==g.locator('#title').inner_text()
            page.click('#closeGame')
        if i<total:page.keyboard.press('ArrowRight')
    assert total == 18 and len(clips) == 7, (total, clips)
print('All 18 slides, 11 decoded images, seven decoded clips, four playable scenes, offline; no external requests or page errors.')
