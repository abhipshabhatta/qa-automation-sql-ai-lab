
from uuid import uuid4

from playwright.sync_api import Page, expect


def test_browser_remaining_balance_demo(
    page: Page, app_server
):
    # Create a unique customer
    customer = f"AI Browser Demo {uuid4().hex[:8]}"

    # Open the real OrderSprout application
    page.goto(app_server["url"] + "/orders/new")

    # Fill in the order details
    page.locator("#customer").fill(customer)
    page.locator("#item").fill("Birthday cake")
    page.locator("#delivery_date").fill("2026-12-20")
    page.locator("#status").select_option("New")
    page.locator("#total").fill("50.00")
    page.locator("#paid").fill("10.00")

    # Create the order
    page.get_by_role(
        "button", name="Save order"
    ).click()

    # Find the order on the homepage
    order_row = page.locator("tbody tr").filter(
        has_text=customer
    )

    expect(order_row).to_have_count(1)

    # Verify the application displays the real balance
    expect(order_row).to_contain_text("€40.00")

    # Deliberately use an incorrect expectation
    # The test expects €30, but the app shows €40
    expect(order_row).to_contain_text(
        "€30.00",
        timeout=2000,
    )
