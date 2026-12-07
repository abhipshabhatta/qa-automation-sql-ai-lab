
import json
import subprocess
import sys
from pathlib import Path
from urllib.request import Request, urlopen


PROJECT = Path(__file__).resolve().parents[1]
AI_DIR = PROJECT / "ai-testing"

DEMO_TEST = (
    PROJECT / "tests" / "demo_browser_failure.py"
)

# Run the real Playwright browser demonstration
result = subprocess.run(
    [
        sys.executable,
        "-m",
        "pytest",
        str(DEMO_TEST),
        "-v",
        "--tb=short",
    ],
    cwd=PROJECT,
    capture_output=True,
    text=True,
    timeout=120,
)

failure_output = result.stdout + result.stderr

# A test failure should produce return code 1
if result.returncode != 1:
    raise RuntimeError(
        "Expected the demonstration to fail, "
        f"but Pytest returned {result.returncode}.\n"
        + failure_output
    )

# Ensure the failure is the expected assertion
if (
    "€30.00" not in failure_output
    or "AssertionError" not in failure_output
):
    raise RuntimeError(
        "The demonstration failed for an unexpected reason.\n"
        + failure_output
    )

print("Captured the expected browser assertion failure.")

# Read the test source code
test_source = DEMO_TEST.read_text(encoding="utf-8")

# Give AI both the error and the source code
prompt = f"""
You are a QA engineer investigating a Playwright failure.

Analyse the failure using only the supplied evidence.

IMPORTANT:
- Distinguish application defects from test defects.
- Identify the actual and expected balances correctly.
- Check the arithmetic: total minus paid.
- Do not invent application requirements.
- Do not assume a failed test proves an app bug.
- Do not suggest weakening tests to make them pass.
- Do not claim you executed or fixed anything.

Explain:

1. What test failed?
2. What was expected?
3. What did the browser actually display?
4. What is the likely root cause?
5. What correction would be appropriate?
6. What additional verification would you recommend?

PYTEST FAILURE:

{failure_output}

TEST SOURCE CODE:

{test_source}
"""

payload = {
    "model": "qwen2.5:1.5b",
    "prompt": prompt,
    "stream": False,
}

request = Request(
    "http://127.0.0.1:11434/api/generate",
    data=json.dumps(payload).encode("utf-8"),
    headers={"Content-Type": "application/json"},
    method="POST",
)

with urlopen(request, timeout=180) as response:
    model_result = json.load(response)

analysis = model_result["response"]

# Save the results for review
report = AI_DIR / "browser-failure-analysis.md"

report.write_text(
    "# AI-003 - Browser Test Failure Analysis\n\n"
    "## Actual Pytest output\n\n"
    "```text\n"
    + failure_output
    + "\n```\n\n"
    "## AI-generated explanation\n\n"
    + analysis
    + "\n\n"
    "## Human evaluation\n\n"
    "Not yet evaluated.\n",
    encoding="utf-8",
)

print("\nAI analysis:\n")
print(analysis)
print(f"\nReport saved: {report}")
