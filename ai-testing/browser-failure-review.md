
# AI-003 - Human Review of Browser Failure Analysis

## Objective

Evaluate how accurately a local AI model
explains a real Playwright test failure
against the OrderSprout application.

## Technologies

- Python
- Playwright
- Pytest
- Flask
- SQLite
- Ollama
- Qwen 2.5 (1.5B)

## Test Scenario

Playwright creates an order with:

- Order total: €50.00
- Amount paid: €10.00
- Correct remaining balance: €40.00

The test deliberately expects €30.00
instead of €40.00.

## Actual Test Result

The browser displays €40.00 correctly.

The final Playwright assertion fails because
it incorrectly expects €30.00.

This is an intentional test defect,
not an observed OrderSprout application bug.

## AI Analysis

The AI correctly:

- Identified the failing test.
- Recognized the browser displayed €40.00.
- Identified an incorrect test expectation
  as the likely cause.
- Recommended using €40.00.

However, the AI also incorrectly stated
that the failing assertion expected €40.00.

The actual failing assertion expected €30.00.

## Human Evaluation

The AI's root-cause explanation was mostly
correct but contained a factual inconsistency.

The reviewer verified the failure against
the Playwright output and the test source.

## Conclusion

The AI successfully assisted with investigating
a real browser test failure.

However, its response required human review.

A failed automated test does not automatically
mean the application contains a bug.

The cause may be an incorrect test expectation,
an environment issue, or an application defect.
