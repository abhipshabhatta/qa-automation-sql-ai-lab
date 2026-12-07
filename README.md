
# QA Automation, SQL & AI Lab

A practical software quality assurance project using
Python, Playwright, Pytest, SQLite, GitHub Actions,
and locally running AI models.

## Project Overview

This project demonstrates functional testing,
browser automation, database validation,
continuous integration, and AI-assisted QA.

The application under test is OrderSprout,
a separate Flask-based order management application.

OrderSprout repository:
https://github.com/abhipshabhatta/OrderSprout

The project is ongoing and designed for practical
learning and portfolio development.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Automated tests and AI integration |
| Playwright | Browser automation |
| Pytest | Test execution and assertions |
| SQLite / SQL | Database validation |
| Flask | Application under test |
| Git / GitHub | Version control |
| GitHub Actions | Continuous integration |
| pytest-html | HTML test reports |
| Ollama | Running local AI models |
| Qwen 2.5 (1.5B) | AI-assisted testing |

## Automated Tests

Eight standard automated tests have been
implemented for OrderSprout.

| ID | Test | Description |
|---|---|---|
| AUTO-001 | Homepage | Checks the homepage loads successfully |
| AUTO-002 | Create Order | Creates an order and verifies displayed information |
| AUTO-003 | SQL Validation | Checks that order information is saved correctly |
| AUTO-004 | Edit Order | Updates payment and order status |
| AUTO-005 | Invalid Payment | Rejects payments greater than the order total |
| AUTO-006 | Required Fields | Checks browser-side and server-side validation |
| AUTO-007 | SQL Order Update | Verifies edited order values in SQLite |
| AUTO-008 | Order Statistics | Uses COUNT, SUM, WHERE and GROUP BY |

### Test Execution

Tests use Playwright to interact with OrderSprout
and Pytest to validate expected behavior.

SQL queries verify database records and
payment calculations.

Positive and negative scenarios are included.

## Automated Test Environment

The tests use a fixture in:

    tests/conftest.py

The fixture automatically:

1. Creates a temporary SQLite database.
2. Selects an available local port.
3. Starts the OrderSprout Flask application.
4. Waits for the server to become available.
5. Provides the server URL and database path.
6. Stops the test server after execution.

No manual Flask server startup is necessary
when running the automated tests.

## Project Structure

    QA-automation-SQL-AI-lab/
    |
    |-- tests/
    |   |-- conftest.py
    |   |-- test_orders_ui.py
    |   |-- test_create_order.py
    |   |-- test_orders_database.py
    |   |-- test_edit_order.py
    |   |-- test_invalid_payment.py
    |   |-- test_required_fields.py
    |   |-- test_order_update_sql.py
    |   |-- test_order_statistics.py
    |   |-- test_ai_generated_payment.py
    |   |-- demo_browser_failure.py

    |
    |-- ai-testing/
    |   |-- analyze_failure.py
    |   |-- demo_failure_test.py
    |   |-- failure-analysis.md
    |   |-- ai-analysis-review.md
    |   |-- ai-payment-test-results.md
    |   |-- ai-test-case-review.md
    |   |-- order-creation-prompt.md
    |-- analyze_browser_failure.py
    |-- browser-failure-analysis.md
    |-- browser-failure-review.md

    |
    |-- sql/
    |-- docs/
    |-- .github/workflows/
    |-- README.md
    |-- requirements.txt

## Local Setup

Python 3.9 or newer is required for the project.

Clone the QA Lab and OrderSprout repositories
into the same parent directory.

    git clone https://github.com/abhipshabhatta/OrderSprout.git
    git clone https://github.com/abhipshabhatta/qa-automation-sql-ai-lab.git

Prepare the OrderSprout environment:

    cd OrderSprout
    python3 -m venv .venv
    source .venv/bin/activate
    python -m pip install -r requirements.txt
    deactivate

Prepare the QA Lab environment:

    cd ../qa-automation-sql-ai-lab
    python3 -m venv .venv
    source .venv/bin/activate
    python -m pip install -r requirements.txt
    python -m playwright install chromium

## Running Automated Tests

From the QA Lab folder, activate its environment:

    source .venv/bin/activate

Run all tests:

    python -m pytest tests/ -v

The AI-generated payment test is skipped unless
the RUN_LOCAL_AI environment variable is enabled.

### Generate an HTML Report

    python -m pytest tests/ -v --html=reports/test-report.html --self-contained-html

Open the report on macOS:

    open reports/test-report.html

## Continuous Integration

GitHub Actions runs the standard test suite
on pushes to main and pull requests targeting main.

Workflow:

    .github/workflows/qa-tests.yml

The workflow:

1. Checks out the QA Lab and OrderSprout.
2. Sets up Python 3.11.
3. Installs the application and test dependencies.
4. Installs Chromium.
5. Runs automated tests.
6. Uploads the HTML test report.

The latest verified pull-request workflow
completed with 8 passed and 1 skipped.


## AI-Assisted Testing

Three AI-assisted testing experiments have been
implemented using Qwen 2.5 (1.5B) through Ollama:

- AI-001: AI-generated payment test data
- AI-002: AI-assisted Python test failure analysis
- AI-003: AI-assisted Playwright browser failure analysis

All three experiments have been executed locally.
The AI-generated outputs are verified using
predefined assertions or human review.


### AI-001: AI-Generated Payment Scenarios

File:

    tests/test_ai_generated_payment.py

Python requests three payment scenarios
from the local AI model:

- Invalid payment
- Fully paid order
- Partially paid order

Python validates the generated numbers.

Playwright submits the test data to OrderSprout.

SQL verifies whether the orders were saved
with the correct payment values.

The AI provides the input data, but predefined
assertions determine the test outcomes.

### Running AI-001

Install Ollama and download the model:

    ollama pull qwen2.5:1.5b

Keep Ollama running.

From the QA Lab environment:

    RUN_LOCAL_AI=1 python -m pytest tests/test_ai_generated_payment.py -v -s --headed

This test has been verified locally.

The three scenarios currently run inside
one Pytest test function.

### AI-002: AI-Assisted Failure Analysis

Files:

    ai-testing/analyze_failure.py
    ai-testing/demo_failure_test.py

This experiment deliberately produces
a Pytest assertion failure.

The Python analyzer:

1. Executes the demonstration test.
2. Captures the failure output.
3. Reads the demonstration test source.
4. Sends both to the local Qwen model.
5. Requests a debugging explanation.
6. Saves a Markdown analysis report.

Run the analyzer:

    python ai-testing/analyze_failure.py

The initial AI explanation contained factual
errors and reversed expected and actual values.

After improving the prompt and providing
source code, the explanation became more accurate.

Human review was still needed because the
suggested correction remained incomplete.



### AI-003: Browser Test Failure Analysis

Files:
- tests/demo_browser_failure.py
- ai-testing/analyze_browser_failure.py
- ai-testing/browser-failure-analysis.md
- ai-testing/browser-failure-review.md

This experiment uses Playwright to create a
real order in OrderSprout.

The test deliberately expects an incorrect
remaining balance, causing an assertion failure.

The Python analyzer captures the failure,
sends it and the test source code to Ollama,
and saves Qwen's debugging explanation.

#### Running AI-003

From the QA Lab directory, with Ollama running:

    python ai-testing/analyze_browser_failure.py

#### Findings

The AI correctly identified an incorrect
test expectation as the likely cause.

However, it incorrectly described the
expected value in one part of its response.

Human review confirmed that the application
displayed the correct balance.

No actual OrderSprout defect was demonstrated.

#### Limitations

This is a controlled failure investigation,
not autonomous bug discovery.

The AI provides debugging suggestions,
which must be verified by a human tester.


### AI Limitations

AI-generated output is not always accurate.

The local AI model may:
- Generate incorrect or repetitive test data.
- Misinterpret failure messages.
- Confuse expected and actual values.
- Suggest incorrect or incomplete fixes.
- Produce different answers for the same input.

AI-001 uses AI-generated test data but relies
on predefined assertions to evaluate results.

AI-002 and AI-003 use intentionally failing
tests to investigate AI-assisted debugging.

Neither experiment demonstrates a confirmed
defect in the OrderSprout application.

AI-generated conclusions must be verified
against the source code, actual test results,
and application requirements.


## Git Workflow

Development is organized using feature branches
and pull requests.

Example workflow:

    git switch main
    git pull origin main
    git switch -c feature/example
    git add .
    git commit -m "test: add example test"
    git push -u origin feature/example

Changes are reviewed through GitHub pull requests
before being merged into main.

## Learning Outcomes

This project has provided practical experience in:

- Positive and negative functional testing
- Browser automation
- SQL database validation
- Test fixtures and environment isolation
- Automated test reporting
- Git branches, commits and pull requests
- CI with GitHub Actions
- Local AI model integration
- AI-generated test data
- AI-assisted debugging
- Evaluating AI accuracy and limitations


## Project Status

Ongoing personal QA engineering learning project.

### Completed

- 8 automated functional and SQL tests
- GitHub Actions CI pipeline
- Automated HTML test reports
- AI-001: AI-generated payment testing
- AI-002: AI-assisted Python failure analysis
- AI-003: AI-assisted browser failure analysis
- Git branching and pull request workflow

### Possible Future Improvements

- Boundary-value and edge-case testing
- Automated evaluation of AI-generated data
- AI-assisted test coverage analysis
- Analysis of naturally occurring test failures
- Improved AI test reports and evidence collection
