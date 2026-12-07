
# AI-002 - Human Evaluation of AI Failure Analysis

## Objective

Evaluate whether a local AI model can accurately
explain a real Pytest failure.

## Tools

- Python
- Pytest
- Ollama
- Qwen 2.5 (1.5B)

## Demonstration

The test deliberately uses an incorrect
expected remaining balance.

Test data:
- Total: €50
- Paid: €10
- Actual remaining balance: €40
- Expected remaining balance: €30

## Initial AI analysis

The AI identified the assertion failure but
reversed the expected and actual values.

It also suggested incorrect corrections and
speculated about an application defect without
sufficient evidence.

## Improved AI analysis

After improving the prompt and providing the
test source code, the AI correctly identified:

- Expected value: €30
- Actual value: €40
- Root cause: Incorrect test expectation

However, the suggested code correction was
incomplete because it did not actually change
the incorrect expected value.

## Verified root cause

The test intentionally expects €30 even though
€50 minus €10 equals €40.

This is a test-code issue, not an observed
OrderSprout defect.

## Conclusion

The second AI response was more accurate,
but it still required human review.

AI can assist with failure investigation,
but its explanations and suggested fixes
should not be trusted without verification.
