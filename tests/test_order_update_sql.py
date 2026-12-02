import sqlite3
from uuid import uuid4

from playwright.sync_api import Page, expect

def test_order_update_in_database(page: Page, app_server):
    # Create a unique customer name
    customer = f"SQL Update Customer {uuid4().hex[:8]}"

    # Open the New Order form
    page.goto(app_server["url"] + "/orders/new")

    # Create an order
    page.locator("#customer").fill(customer)
    page.locator("#item").fill("Birthday cake")
    page.locator("#delivery_date").fill("2026-12-20")
    page.locator("#status").select_option("New")
    page.locator("#total").fill("50.00")
    page.locator("#paid").fill("10.00")

    page.get_by_role("button", name="Save order").click()

    # Find the order on the homepage
    order_row = page.locator("tbody tr").filter(
        has_text=customer
    )

    expect(order_row).to_have_count(1)

    # Open the Edit Order form
    order_row.get_by_role("link", name="Edit order").click()

    # Change the payment and order status
    page.locator("#paid").fill("30.00")
    page.locator("#status").select_option("In progress")

    # Save the updated order
    page.get_by_role("button", name="Save changes").click()

    expect(page).to_have_url(app_server["url"] + "/")

    # Open the temporary SQLite database
    connection = sqlite3.connect(app_server["database"])

    try:
        # Find the order we just updated
        order = connection.execute(
            """
            SELECT customer, item, total_cents,
                   paid_cents, status
            FROM orders
            WHERE customer = ?
            """,
            (customer,),
        ).fetchone()

    finally:
        connection.close()

    # Confirm the order exists in the database
    assert order is not None

    # Verify the saved information
    assert order[0] == customer
    assert order[1] == "Birthday cake"
    assert order[2] == 5000
    assert order[3] == 3000
    assert order[4] == "In progress"

    # Verify the remaining balance in cents
    assert order[2] - order[3] == 2000
