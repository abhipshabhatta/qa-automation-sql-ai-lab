
import sqlite3
from uuid import uuid4

from playwright.sync_api import Page, expect


def test_invalid_payment(page: Page, app_server):
    # Give the customer a unique name
    customer = f"Invalid Payment {uuid4().hex[:8]}"

    # Open the New Order form
    page.goto(app_server["url"] + "/orders/new")

    # Enter the order information
    page.locator("#customer").fill(customer)
    page.locator("#item").fill("Birthday cake")
    page.locator("#delivery_date").fill("2026-12-20")
    page.locator("#status").select_option("New")

    # Enter an invalid payment
    page.locator("#total").fill("50.00")
    page.locator("#paid").fill("80.00")

    # Try to save the order
    page.get_by_role("button", name="Save order").click()

    # Check that the application displays an error
    expect(page.locator("#paid-error")).to_have_text(
        "Paid so far cannot be more than the order total."
    )

    # Check that the form is still visible
    expect(page.locator("#customer")).to_have_value(customer)

    # Open the temporary test database
    connection = sqlite3.connect(app_server["database"])

    try:
        # Count orders saved for this customer
        count = connection.execute(
            "SELECT COUNT(*) FROM orders WHERE customer = ?",
            (customer,),
        ).fetchone()[0]

    finally:
        connection.close()

    # Invalid orders must not be saved
    assert count == 0
