"""Browser regression tests for the paper trading simulator.

From the repository root, run
    python -m pip install pytest playwright
    python -m playwright install chromium
    python -m pytest -q tests/test_tradesphere.py
"""

import os
from pathlib import Path

import pytest
from playwright.sync_api import sync_playwright


@pytest.fixture(scope="module")
def browser():
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=os.getenv("CHROMIUM_PATH"))
        yield browser
        browser.close()


@pytest.fixture
def page(browser):
    # Use an isolated origin and storage for each test. No development server required.
    app = Path(__file__).resolve().parents[1] / "index.html"
    page = browser.new_page(viewport={"width": 1150, "height": 850})
    errors = []
    page.on("pageerror", lambda error: errors.append(str(error)))
    page.route("https://app.test/", lambda route: route.fulfill(path=app))
    page.goto("https://app.test/")
    yield page
    page.close()
    assert not errors, errors


def read(p, sel):
    return p.locator(sel).all_text_contents()


def test_search_and_pagination_across_saved_history(page):
    p = page
    assert "No trades yet" in p.inner_text("#matches")
    history = ["BUY 1 OLD @ 10.00"] + [f"BUY 1 ABC @ {i}.00" for i in range(1, 32)]
    p.evaluate(
        "(history)=>localStorage.setItem('trade-v1',JSON.stringify({cash:9000,positions:{OLD:1,ABC:31},history}))",
        history,
    )
    p.reload()
    assert p.locator("#history p").count() == 30
    p.click("#more")
    assert p.is_hidden("#more") and read(p, "#history p") == history[::-1]
    p.fill("#filter", " old ")
    assert read(p, "#history p") == [history[0]]
    p.fill("#filter", "zzzz")
    assert "No matching trades" in p.inner_text("#matches")
    p.fill("#filter", "")
    assert p.locator("#history p").count() == 30
    p.fill("#symbol", "ABC")
    p.fill("#price", "11.05")
    p.fill("#qty", "2")
    p.select_option("#side", "Sell")
    p.click("#trade button")
    assert read(p, "#history p")[0] == "SELL 2 ABC @ 11.05"
    assert "9022.10" in p.inner_text("#cash")


def test_failed_orders_do_not_change_cash_or_positions(page):
    page.fill("#symbol", "demo")
    page.fill("#price", "125")
    page.fill("#qty", "2")
    page.click("#trade button")
    saved = page.evaluate("localStorage.getItem('trade-v1')")
    assert "99750.00" in page.inner_text("#cash")
    for side, qty in [("Sell", "3"), ("Buy", "1000")]:
        page.select_option("#side", side)
        page.fill("#qty", qty)
        page.click("#trade button")
        assert "Insufficient" in page.inner_text("#msg")
        assert page.evaluate("localStorage.getItem('trade-v1')") == saved
    page.reload()
    assert page.inner_text("#holdings") == "DEMO: 2 units"
    assert page.locator("#history p").count() == 1


def test_order_preview_does_not_execute_until_submission(page):
    page.fill("#symbol", "DEMO")
    page.fill("#price", "11.05")
    page.fill("#qty", "2")
    assert "22.10" in page.inner_text("#preview")
    assert "99977.90" in page.inner_text("#preview")
    assert "100000.00" in page.inner_text("#cash")
    assert page.evaluate("localStorage.getItem('trade-v1')") is None
    page.select_option("#side", "Sell")
    assert "Insufficient holdings" in page.inner_text("#preview")
    page.select_option("#side", "Buy")
    page.click("#trade button")
    assert "99977.90" in page.inner_text("#cash")
    page.select_option("#side", "Sell")
    assert "100000.00" in page.inner_text("#preview")
    page.fill("#qty", "1.5")
    assert not page.inner_text("#preview")
