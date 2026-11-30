"""Play six real expeditions via UI; capture and compare against the Python checker."""
import shutil,sys
from pathlib import Path
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent.parent
sys.path.insert(0,str(root))
from quest import read_configuration,simulate
out=root/'evidence'/'game';out.mkdir(exist_ok=True)
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path=shutil.which('chromium'))
    page=browser.new_page(viewport={'width':400,'height':720},device_scale_factor=2,offline=True)
    errors=[];page.on('pageerror',lambda exc:errors.append(str(exc)))
    page.goto((root/'Rookery.html').as_uri())
    def snap(name): page.screenshot(path=out/(name+'.png'))
    for case in ('original','moved','tired'):
        for n in (0,1):
            page.click('#setup');page.select_option('#rules',case);page.select_option('#profile',str(n));page.click('#start')
            idx=0
            while idx<5:
                if case=='original' and n==0 and idx==0:snap('chart')
                page.click(f'[data-site="{idx}"]');act=page.locator('#act')
                if case=='original' and n==0 and idx in (1,2,3,4):snap('quest'+str(idx+1))
                if case=='moved' and n==1 and idx==3:snap('moved-ready')
                if act.is_disabled():break
                act.click();idx+=1
            observed=simulate(read_configuration(root/'cases'/f'{case}.json'),n);assert observed.completed==idx,(case,n,idx)
            if idx==5:assert page.locator('#title').inner_text()=='Reed heron recorded'
            else:assert observed.shortfalls[0].resource in page.locator('#act').inner_text()
            snap(f'{case}-{n}');print(case,n,idx,page.locator('#title').inner_text())
    assert not errors,errors
    browser.close()
