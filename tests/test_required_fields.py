
import sqlite3
from uuid import uuid4

from playwright.sync_api import Page, expect


def test_customer_name_required(page: Page, app_server):
    # Give this test order a unique item name
    item = f"Required Field Test {uuid4().hex[:8]}"

    # Open the New Order form
    page.goto(app_server["url"] + "/orders/new")

    # Leave the customer name empty
    page.locator("#customer").fill("")

    # Fill in all the other required information
    page.locator("#item").fill(item)
    page.locator("#delivery_date").fill("2026-12-20")
    page.locator("#status").select_option("New")
    page.locator("#total").fill("50.00")
    page.locator("#paid").fill("10.00")

    # Part 1: Check browser validation
    customer_field = page.locator("#customer")

    assert customer_field.evaluate(
        "(element) => element.checkValidity()"
    ) is False

    # Try to save without a customer name
    page.get_by_role("button", name="Save order").click()

    # The browser should keep us on the form
    expect(page).to_have_url(
        app_server["url"] + "/orders/new"
    )

    # Part 2: Check server validation
    # Temporarily bypass the browser's required check
    customer_field.evaluate(
        "(element) => element.removeAttribute('required')"
    )

    # Submit the form to Flask
    page.get_by_role("button", name="Save order").click()

    # Flask should display its validation error
    expect(page.locator("#customer-error")).to_have_text(
        "Customer name is required."
    )

    # Part 3: Check the database using SQL
    connection = sqlite3.connect(app_server["database"])

    try:
        count = connection.execute(
            "SELECT COUNT(*) FROM orders WHERE item = ?",
            (item,),
        ).fetchone()[0]

    finally:
        connection.close()

    # The invalid order must not exist
    assert count == 0
