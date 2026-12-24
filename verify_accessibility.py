"""Smoke-test keyboard access and rendered layout of the offline downloads."""

import re
from pathlib import Path

from playwright.sync_api import Locator, Page, expect

from verify_browser import offline_page

ROOT = Path(__file__).resolve().parent


def check_width(page: Page) -> None:
    width, content = page.evaluate('[innerWidth, document.documentElement.scrollWidth]')
    assert content <= width, f'{page.url}: horizontal overflow ({content} > {width})'


def check_controls(scope: Locator) -> None:
    for control in scope.locator('button:visible, select:visible, [role=button]:visible, video:visible').all():
        expect(control).to_have_accessible_name(re.compile(r'\S'))
        if control.is_enabled():
            assert control.evaluate('el => el.tabIndex >= 0'), f'Not tabbable: {control}'


def check_game(page: Page) -> None:
    press = page.keyboard.press
    setup = page.get_by_role('button', name='Expedition setup')
    check_width(page)
    check_controls(page.locator('main'))
    press('Tab')
    expect(setup).to_be_focused()
    press('Enter')
    menu = page.get_by_role('dialog', name='Plan an expedition')
    expect(menu).to_be_visible()
    check_controls(menu)
    check_width(page)
    expect(menu.get_by_role('combobox', name='Event rules')).to_be_focused()
    press('Escape')
    expect(setup).to_be_focused()
    press('Enter')
    press('Tab')
    expect(menu.get_by_role('combobox', name='Starting inventory')).to_be_focused()
    press('ArrowDown')
    press('Tab')
    expect(menu.get_by_role('button', name='Start from shore')).to_be_focused()
    press('Enter')
    expect(setup).to_be_focused()
    expect(page.locator('#pack')).to_contain_text('incubator: 1')
    press('Tab')
    expect(page.get_by_role('button', name='South Light', exact=True)).to_be_focused()
    press('Space')
    expect(page.get_by_role('button', name='Land at South Light')).to_be_focused()
    check_width(page)
    press('Enter')
    expect(page.get_by_role('button', name='Visit Speckle Nest')).to_be_focused()
    check_width(page)


# Measure actual line fragments after scaling, including text inside clipped ancestors.
SLIDE_LAYOUT = """slide => {
    const nav = document.querySelector('nav').getBoundingClientRect();
    const stage = slide.parentElement.getBoundingClientRect();
    if (stage.left < -1 || stage.right > innerWidth + 1 || stage.top < -1 ||
        stage.bottom > innerHeight + 1 || nav.bottom > stage.bottom + 1) return 'stage/nav outside viewport';
    const walker = document.createTreeWalker(slide, NodeFilter.SHOW_TEXT);
    const range = document.createRange();
    for (let node; node = walker.nextNode();) {
        const text = node.data.trim().slice(0, 60);
        if (!text) continue;
        range.selectNodeContents(node);
        for (const line of range.getClientRects()) {
            if (line.bottom > nav.top + 1) return `navigation overlap: ${text}`;
            for (let el = node.parentElement; el; el = el.parentElement) {
                const style = getComputedStyle(el), box = el.getBoundingClientRect();
                if ((style.overflowX !== 'visible' && (line.left < box.left - 1 || line.right > box.right + 1)) ||
                    (style.overflowY !== 'visible' && (line.top < box.top - 1 || line.bottom > box.bottom + 1)))
                    return `clipped by ${el.tagName}: ${text}`;
            }
        }
    }
}"""


def check_scene(page: Page) -> None:
    press = page.keyboard.press
    press('Shift+Tab')
    expect(page.get_by_role('button', name='Previous slide')).to_be_focused()
    press('Shift+Tab')
    opener = page.get_by_role('button', name='Open playable scene')
    expect(opener).to_be_focused()
    press('Enter')
    dialog = page.get_by_role('dialog', name='Playable Rookery expedition')
    expect(dialog.get_by_role('button', name='Return to slide')).to_be_focused()
    game = dialog.frame_locator('iframe')
    action = game.get_by_role('button', name='Open the supply chest')
    expect(action).to_be_visible()
    press('Shift+Tab')
    expect(action).to_be_focused()
    press('Space')
    expect(game.get_by_role('button', name='Visit Lantern House')).to_be_focused()
    press('Escape')
    expect(dialog).to_be_hidden()
    expect(opener).to_be_focused()


def check_deck(page: Page) -> None:
    press = page.keyboard.press
    expect(page.locator('section')).to_have_count(18)
    for number in range(1, 19):
        slide = page.locator(f'#s{number}')
        expect(slide).to_be_visible()
        expect(slide.get_by_role('heading')).to_be_visible()
        page.evaluate('Promise.all([...document.querySelectorAll("section.on img")].map(i => i.decode()))')
        check_width(page)
        check_controls(page.locator('main'))
        issue = slide.evaluate(SLIDE_LAYOUT)
        assert not issue, f'Slide {number}: {issue}'
        if number == 1:
            press('Tab')
            expect(page.get_by_role('button', name='Next slide')).to_be_focused()
            press('Enter')
        else:
            if number == 2:
                check_scene(page)
            press('ArrowRight')
    press('ArrowLeft')
    expect(page.locator('#s17')).to_be_visible()
    press('Home')
    expect(page.locator('#s1')).to_be_visible()


def main() -> None:
    for width, height in [(320, 640), (390, 844)]:
        with offline_page(
            ROOT / 'Rookery.html', f'keyboard-game-{width}',
            viewport={'width': width, 'height': height}, reduced_motion='reduce',
        ) as page:
            check_game(page)
    with offline_page(
        ROOT / 'Present-Rookery.html', 'keyboard-deck',
        viewport={'width': 960, 'height': 640}, reduced_motion='reduce',
    ) as page:
        check_deck(page)
    print('Keyboard, focus, named controls and layout passed for mobile game and 18 slides.')


if __name__ == '__main__':
    main()
