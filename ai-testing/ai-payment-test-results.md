
# AI-001 - AI-Generated Payment Testing

## Objective

Use a locally running AI model to generate
payment test data and execute real automated
tests against OrderSprout.

## Technologies

- Ollama
- Qwen 2.5 (1.5B)
- Python
- Playwright
- Pytest
- Flask
- SQLite

## How it works

1. Python sends a prompt to Ollama's local API.
2. Qwen generates three payment scenarios in JSON.
3. Python validates the AI-generated values.
4. Playwright submits each scenario to OrderSprout.
5. Pytest verifies the application's behavior.
6. SQL confirms whether each order was saved.

## Actual AI-generated scenarios

| Scenario | Total | Paid | Result |
|---|---|---|---|
| Invalid | €50 | €80 | PASS |
| Fully paid | €40 | €40 | PASS |
| Partially paid | €70 | €60 | PASS |

## Test execution

Command:

RUN_LOCAL_AI=1 python -m pytest tests/test_ai_generated_payment.py -v -s --headed

Result:

1 passed in 5.62 seconds.

Three scenarios were verified inside one Pytest test.

## AI observations

The model reused some example values from
the prompt instead of generating entirely
different amounts.

This shows why AI-generated data needs
independent validation.

## Conclusion

The AI model successfully supplied usable
test data for real browser automation.

Python validated the generated data,
Playwright executed the scenarios,
and SQLite confirmed the saved results.

AI generated test inputs but did not determine
whether the application passed or failed.
