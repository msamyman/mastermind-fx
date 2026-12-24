import re
from playwright.sync_api import FrameLocator, Page, expect

APP_URL = "https://mastermind-fx.streamlit.app"


def get_app_frame(page: Page) -> FrameLocator:
    page.goto(APP_URL, wait_until="domcontentloaded")
    app = page.frame_locator("iframe").first
    expect(app.get_by_text("MASTERMIND")).to_be_visible(timeout=30000)
    return app


def test_select_orbs_and_submit_guess(page: Page):
    app = get_app_frame(page)

    # Select 4 orbs (Classic 4x6 mode), waiting for Streamlit rerun after each click
    orb_btn = app.get_by_role("button", name="🔴")
    for count in range(1, 5):
        orb_btn.click()
        expect(app.get_by_text(f"{count} / 4")).to_be_visible(timeout=10000)

    # Submit button becomes enabled and submits guess
    submit_btn = app.get_by_role("button", name=re.compile("Cast Sequence", re.I))
    expect(submit_btn).to_be_enabled(timeout=10000)
    submit_btn.click()

    # History board updates with #1 and attempts drop from 10 to 9
    expect(app.get_by_text("#1")).to_be_visible(timeout=10000)
    expect(app.get_by_text("9 / 10")).to_be_visible(timeout=10000)


def test_tips_and_give_up(page: Page):
    app = get_app_frame(page)

    # Click TIPS button to reveal first secret orb
    tips_btn = app.get_by_role("button", name="TIPS")
    tips_btn.click()

    # Click Give Up (white flag) button
    flag_btn = app.get_by_role("button", name="⚑")
    flag_btn.click()

    # Game over banner appears and secret sequence is revealed
    expect(app.get_by_text(re.compile("GAME OVER", re.I))).to_be_visible(timeout=10000)


def test_language_switch_tc(page: Page):
    app = get_app_frame(page)

    # In newer Streamlit versions, stExpandSidebarButton IS the <button> itself
    expand_btn = app.locator(
        '[data-testid="stExpandSidebarButton"], '
        '[data-testid="collapsedControl"] button, '
        'header[data-testid="stHeader"] button'
    ).first
    expand_btn.click()

    app.get_by_role("button", name="繁").click()
    expect(app.get_by_text("解碼大師")).to_be_visible(timeout=10000)


def test_mobile_no_horizontal_scroll(page: Page):
    page.set_viewport_size({"width": 390, "height": 844})
    app = get_app_frame(page)

    # Check horizontal overflow inside the Streamlit app iframe
    has_overflow = app.locator("html").evaluate(
        "el => el.scrollWidth > el.clientWidth"
    )
    assert not has_overflow, "Horizontal scroll detected on mobile viewport!"
