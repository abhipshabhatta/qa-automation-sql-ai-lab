
from uuid import uuid4

from playwright.sync_api import Page, expect


def test_edit_order(page: Page, app_server):
    # Create a unique customer for this test
    customer = f"Edit Test Customer {uuid4().hex[:8]}"

    # Step 1: Open the New Order form
    page.goto(app_server["url"] + "/orders/new")

    # Step 2: Create an order
    page.locator("#customer").fill(customer)
    page.locator("#item").fill("Birthday cake")
    page.locator("#delivery_date").fill("2026-12-15")
    page.locator("#status").select_option("New")
    page.locator("#total").fill("50.00")
    page.locator("#paid").fill("10.00")

    page.get_by_role("button", name="Save order").click()

    # Step 3: Find the newly created order
    order_row = page.locator("tbody tr").filter(
        has_text=customer
    )

    expect(order_row).to_have_count(1)
    expect(order_row).to_contain_text("€40.00")

    # Step 4: Open the Edit Order form
    order_row.get_by_role("link", name="Edit order").click()

    # Step 5: Update the payment and status
    page.locator("#paid").fill("30.00")
    page.locator("#status").select_option("In progress")

    # Step 6: Save the changes
    page.get_by_role("button", name="Save changes").click()

    # Step 7: Check the updated information
    expect(page).to_have_url(app_server["url"] + "/")

    updated_row = page.locator("tbody tr").filter(
        has_text=customer
    )

    expect(updated_row).to_have_count(1)
    expect(updated_row).to_contain_text("In progress")
    expect(updated_row).to_contain_text("€50.00")
    expect(updated_row).to_contain_text("€30.00")
    expect(updated_row).to_contain_text("€20.00")
