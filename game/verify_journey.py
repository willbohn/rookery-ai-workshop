"""Test the player's complete journey and recovery through visible controls, offline."""
from pathlib import Path
import sys

root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root))
from verify_browser import offline_page
import quest

with offline_page(root / 'Rookery.html', 'journey', viewport={'width':390,'height':844}, has_touch=True) as page:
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
        if completed < 5:
            page.get_by_role('button',name='Visit ').tap()

        result = quest.simulate(quest.read_configuration(root / 'cases' / f'{rules}.json'), int(profile))
        progress = page.locator('#kicker').inner_text().split('/')[-1].strip()
        action = page.locator('#act')
        blocked = action.is_disabled()
        if blocked:
            assert progress.startswith('QUEST '), progress
            actual_count = int(progress.split()[1]) - 1
            blocker = (page.locator('#title').inner_text(), action.inner_text())
        else:
            assert progress.endswith(' COMPLETE'), progress
            actual_count = int(progress.split()[0])
            blocker = None
        expected = None
        if result.blocked:
            expected = (result.blocked.title, f'Blocked · missing {result.shortfalls[0].resource}')
        assert (actual_count, blocker) == (result.completed, expected), (
            rules, profile, actual_count, blocker, result.completed, expected)

        if completed == 5:
            assert 'badge: 1' in page.locator('#pack').inner_text()
            button('Sail again').tap();button('Keep playing').tap()
            assert page.get_by_role('heading',name='Reed heron recorded').is_visible()
        else:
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
print('Six journeys checked. Each blocked trip recovers to a full five-quest finish; cancel preserves progress.')
