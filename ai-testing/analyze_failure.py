
import json
import subprocess
import sys
from pathlib import Path
from urllib.request import Request, urlopen


PROJECT = Path(__file__).resolve().parents[1]
AI_DIR = PROJECT / "ai-testing"

# Run the intentionally failing demonstration test
result = subprocess.run(
    [
        sys.executable,
        "-m",
        "pytest",
        str(AI_DIR / "demo_failure_test.py"),
        "-q",
        "--tb=short",
    ],
    cwd=PROJECT,
    capture_output=True,
    text=True,
    timeout=60,
)

failure_output = result.stdout + result.stderr

# We expect exactly a normal test failure
if result.returncode != 1:
    raise RuntimeError(
        "Expected a deliberate test failure, "
        f"but Pytest returned {result.returncode}.\n"
        + failure_output
    )

print("Captured the Pytest failure.")


test_source = (
    AI_DIR / "demo_failure_test.py"
).read_text(encoding="utf-8")


# Ask our local AI model to investigate

prompt = f"""
You are a QA engineer reviewing a Pytest failure.

Analyse the failure carefully.

IMPORTANT RULES:
- Use only the evidence provided.
- Identify the actual and expected values correctly.
- Do not reverse actual and expected values.
- Do not assume the application was executed.
- Do not suggest changing expected values simply
  to make a test pass.
- Do not claim a bug exists without evidence.
- Check any arithmetic before explaining it.

Provide these sections:

1. Observed failure
   - Test name
   - Expected value
   - Actual value

2. Root cause
   - Is this a test expectation problem,
     an application defect, or uncertain?
   - Explain your reasoning.

3. Recommended correction
   - Show a corrected assertion only if justified.

4. Evidence limitations
   - Explain what cannot be concluded from
     the available failure information.

Here is the Pytest failure output: 

{failure_output}

Here is the test source code:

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

# Save a Markdown report for human review
report = AI_DIR / "failure-analysis.md"

report.write_text(
    "# AI-002 - Test Failure Analysis\n\n"
    "## Pytest failure\n\n"
    "```text\n"
    + failure_output
    + "\n```\n\n"
    "## AI-generated analysis\n\n"
    + analysis
    + "\n\n"
    "## Human review\n\n"
    "To be completed after checking the AI explanation.\n",
    encoding="utf-8",
)

print("\nAI analysis:\n")
print(analysis)
print(f"\nReport saved to: {report}")
