from playwright.sync_api import expect


def test_example(page):
    page.goto("http://144.31.63.127:5000/")
    page.get_by_test_id("nav-login").click()

    expect(page.get_by_role("heading", name="Authorization")).to_be_visible()

    page.get_by_test_id("login-username").fill("Petya_Grechkin")
    page.get_by_test_id("login-password").fill("Grechkin.2921")
    page.get_by_test_id("login-submit").click()

    expect(page.get_by_text("Invalid login or password.")).to_be_visible()
