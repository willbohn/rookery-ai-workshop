"""Test the player's complete journey and recovery through visible controls, offline."""
from pathlib import Path
import shutil
import tempfile
from playwright.sync_api import sync_playwright

root = Path(__file__).resolve().parents[1]
with tempfile.TemporaryDirectory() as tmp, sync_playwright() as pw:
    game = Path(shutil.copy(root / 'Rookery.html', tmp))
    browser = pw.chromium.launch(executable_path=shutil.which('google-chrome') or shutil.which('chromium'))
    page = browser.new_page(viewport={'width':390,'height':844},has_touch=True,offline=True)
    errors: list[str] = []
    requests: list[str] = []
    page.on('pageerror', lambda error: errors.append(str(error)))
    page.on('request', lambda req: requests.append(req.url) if req.url.startswith(('http:', 'https:')) else None)
    page.goto(game.as_uri())
    button = lambda name: page.get_by_role('button',name=name,exact=True)
    assert 'Visit five islands' in page.locator('#story').inner_text()
    button('North Light').tap()
    assert 'Finish South Light first' in page.get_by_role('status').inner_text()
    for rules,profile,completed in [('original','0',5),('original','1',5),('moved','0',3),('moved','1',5),('tired','0',1),('tired','1',1)]:
        button('Expedition setup').tap()
        page.get_by_label('Event rules').select_option(rules)
        page.get_by_label('Starting inventory').select_option(profile)
        button('Start from shore').tap()
        for _ in range(completed):
            page.get_by_role('button',name='Visit ').tap()
            page.locator('#act').tap()
        if completed == 5:
            assert 'badge: 1' in page.locator('#pack').inner_text()
            button('Sail again').tap();button('Keep playing').tap()
            assert page.get_by_role('heading',name='Reed heron recorded').is_visible()
        else:
            page.get_by_role('button',name='Visit ').tap()
            reason='incubator' if rules=='moved' else 'energy'
            assert button(f'Blocked · missing {reason}').is_disabled()
            button('Restart with original rules').tap();button('Keep playing').tap()
            assert button(f'Blocked · missing {reason}').is_disabled()
            button('Restart with original rules').tap()
            assert page.get_by_label('Event rules').input_value()=='original'
            button('Start from shore').tap()
            for _ in range(5):
                page.get_by_role('button',name='Visit ').tap();page.locator('#act').tap()
            assert 'badge: 1' in page.locator('#pack').inner_text()
    assert not errors and not requests, (errors, requests)
    print('Six journeys checked. Each blocked trip recovers to a full five-quest finish; cancel preserves progress.')
    browser.close()
