
import json
import os
import sqlite3
from decimal import Decimal
from urllib.request import Request, urlopen
from uuid import uuid4

import pytest
from playwright.sync_api import Page, expect


@pytest.mark.skipif(
    os.getenv("RUN_LOCAL_AI") != "1",
    reason="Local Ollama model required",
)
def test_ai_generated_payment_scenarios(page: Page, app_server):
    # Step 1: Ask AI to generate three scenarios
    prompt = """
    Generate payment test data for an order management app.

    Return ONLY valid JSON in exactly this structure:

    {
      "invalid": {"total": "50.00", "paid": "80.00"},
      "fully_paid": {"total": "40.00", "paid": "40.00"},
      "partially_paid": {"total": "70.00", "paid": "20.00"}
    }

    Generate DIFFERENT amounts from the examples.

    Rules:
    - Every amount must have exactly two decimal places.
    - All totals must be positive and below 1000.
    - All payments must be zero or greater.
    - All payments must be below 1000.
    - invalid: paid must be greater than total.
    - fully_paid: paid must equal total.
    - partially_paid: paid must be greater than
      zero and less than total.
    - Return only JSON, no explanations.
    """

    request_data = {
        "model": "qwen2.5:1.5b",
        "prompt": prompt,
        "stream": False,
        "format": "json",
        "options": {"temperature": 0.3},
    }

    request = Request(
        "http://127.0.0.1:11434/api/generate",
        data=json.dumps(request_data).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )

    try:
        with urlopen(request, timeout=180) as response:
            result = json.load(response)
    except OSError as error:
        pytest.fail(f"Cannot contact Ollama: {error}")

    # Step 2: Read the AI response
    try:
        scenarios = json.loads(result["response"])
    except (KeyError, ValueError, TypeError) as error:
        pytest.fail(f"Invalid AI response: {error}")

    print("\nAI-generated scenarios:")
    print(json.dumps(scenarios, indent=2))

    # Step 3: Define expected behavior
    expected_behaviors = {
        "invalid": "reject",
        "fully_paid": "accept",
        "partially_paid": "accept",
    }

    assert isinstance(scenarios, dict)
    assert set(scenarios) == set(expected_behaviors)

    # Step 4: Test each AI-generated scenario
    for scenario_name, expected in expected_behaviors.items():
        data = scenarios[scenario_name]

        assert isinstance(data, dict)
        assert set(data) == {"total", "paid"}
        assert all(
            isinstance(data[key], str)
            for key in ("total", "paid")
        )

        total = Decimal(data["total"])
        paid = Decimal(data["paid"])

        # Check that AI produced valid test data
        assert total.as_tuple().exponent == -2
        assert paid.as_tuple().exponent == -2
        assert 0 < total < 1000
        assert 0 <= paid < 1000

        if scenario_name == "invalid":
            assert paid > total
        elif scenario_name == "fully_paid":
            assert paid == total
        else:
            assert 0 < paid < total

        # Create a unique customer for each scenario
        customer = (
            f"AI {scenario_name} {uuid4().hex[:8]}"
        )

        page.goto(app_server["url"] + "/orders/new")

        page.locator("#customer").fill(customer)
        page.locator("#item").fill("AI payment test")
        page.locator("#delivery_date").fill("2026-12-20")
        page.locator("#status").select_option("New")
        page.locator("#total").fill(str(total))
        page.locator("#paid").fill(str(paid))

        page.get_by_role(
            "button", name="Save order"
        ).click()

        # Step 5: Check the application response
        if expected == "reject":
            expect(page.locator("#paid-error")).to_have_text(
                "Paid so far cannot be more than the order total."
            )
        else:
            expect(page).to_have_url(
                app_server["url"] + "/"
            )

            row = page.locator("tbody tr").filter(
                has_text=customer
            )
            expect(row).to_have_count(1)

        # Step 6: Verify the database
        connection = sqlite3.connect(
            app_server["database"]
        )

        try:
            rows = connection.execute(
                """
                SELECT total_cents, paid_cents
                FROM orders
                WHERE customer = ?
                """,
                (customer,),
            ).fetchall()
        finally:
            connection.close()

        if expected == "reject":
            assert len(rows) == 0
        else:
            assert len(rows) == 1

            expected_total = int(total * 100)
            expected_paid = int(paid * 100)

            assert rows[0][0] == expected_total
            assert rows[0][1] == expected_paid

        print(
            f"PASS: {scenario_name} - "
            f"total={total}, paid={paid}"
        )
