
import sqlite3
from uuid import uuid4

from playwright.sync_api import Page, expect


def test_order_statistics(page: Page, app_server):
    # Give our three orders a unique group name
    group = f"QA Stats {uuid4().hex[:8]}"

    # Our three sample orders
    orders = [
        ("Maya", "New", 50, 10),
        ("Alex", "In progress", 80, 30),
        ("Sara", "Delivered", 40, 40),
    ]

    # Part 1: Create three orders using Playwright
    for name, status, total, paid in orders:
        customer = f"{group} {name}"

        page.goto(app_server["url"] + "/orders/new")

        page.locator("#customer").fill(customer)
        page.locator("#item").fill("Birthday cake")
        page.locator("#delivery_date").fill("2026-12-20")
        page.locator("#status").select_option(status)
        page.locator("#total").fill(str(total))
        page.locator("#paid").fill(str(paid))

        page.get_by_role(
            "button", name="Save order"
        ).click()

        # Confirm the order appears on the homepage
        row = page.locator("tbody tr").filter(
            has_text=customer
        )
        expect(row).to_have_count(1)

    # Part 2: Query the temporary SQLite database
    connection = sqlite3.connect(app_server["database"])

    try:
        statistics = connection.execute(
            """
            SELECT
                COUNT(*),
                SUM(total_cents),
                SUM(paid_cents),
                SUM(total_cents - paid_cents)
            FROM orders
            WHERE customer LIKE ?
            """,
            (group + "%",),
        ).fetchone()

        # Part 3: Count orders grouped by status
        status_results = connection.execute(
            """
            SELECT status, COUNT(*)
            FROM orders
            WHERE customer LIKE ?
            GROUP BY status
            """,
            (group + "%",),
        ).fetchall()

    finally:
        connection.close()

    # Part 4: Check the SQL calculations
    assert statistics[0] == 3
    assert statistics[1] == 17000
    assert statistics[2] == 8000
    assert statistics[3] == 9000

    # Check the number of orders in each status
    status_counts = dict(status_results)

    assert status_counts["New"] == 1
    assert status_counts["In progress"] == 1
    assert status_counts["Delivered"] == 1
