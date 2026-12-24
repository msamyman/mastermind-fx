import re
from playwright.sync_api import Page, expect

APP_URL = "https://mastermind-fx.streamlit.app"


def wait_for_app(page: Page):
    page.goto(APP_URL, wait_until="networkidle")
    expect(page.get_by_text("MASTERMIND")).to_be_visible(timeout=20000)


def test_select_orbs_and_submit_guess(page: Page):
    wait_for_app(page)

    # Select 4 orbs (Classic 4x6 mode)
    orb_btn = page.get_by_role("button", name="🔴")
    for _ in range(4):
        orb_btn.click()

    # Submit button becomes enabled and submits guess
    submit_btn = page.get_by_role("button", name=re.compile("Cast Sequence", re.I))
    expect(submit_btn).to_be_enabled()
    submit_btn.click()

    # History board updates with #1 and attempts drop from 10 to 9
    expect(page.get_by_text("#1")).to_be_visible(timeout=10000)
    expect(page.get_by_text("9 / 10")).to_be_visible(timeout=10000)


def test_tips_and_give_up(page: Page):
    wait_for_app(page)

    # Click TIPS button to reveal first secret orb
    tips_btn = page.get_by_role("button", name="TIPS")
    tips_btn.click()

    # Click Give Up (white flag) button
    flag_btn = page.get_by_role("button", name="⚑")
    flag_btn.click()

    # Game over banner appears and secret sequence is revealed
    expect(page.get_by_text(re.compile("GAME OVER", re.I))).to_be_visible(timeout=10000)


def test_language_switch_tc(page: Page):
    wait_for_app(page)

    # Open sidebar (left toggle button) and switch to Traditional Chinese (繁)
    page.get_by_role("button", name="Open sidebar").click()
    page.get_by_role("button", name="繁").click()

    expect(page.get_by_text("密碼大師")).to_be_visible(timeout=10000)


def test_mobile_no_horizontal_scroll(page: Page):
    page.set_viewport_size({"width": 390, "height": 844})
    wait_for_app(page)

    has_overflow = page.evaluate(
        "() => document.documentElement.scrollWidth > document.documentElement.clientWidth"
    )
    assert not has_overflow, "Horizontal scroll detected on mobile viewport!"
