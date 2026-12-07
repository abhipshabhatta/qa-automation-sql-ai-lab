
# QA Automation, SQL & AI Lab

A personal QA testing project using Python, Playwright,
Pytest and SQLite.

## About This Project

I created this project to learn software quality assurance
through practical testing.

I use OrderSprout, my separate Flask order-management
application, as the application under test.

My goal is to learn browser automation, SQL validation,
test reporting, GitHub workflows and AI-assisted testing.

## Technologies Used

- Python - writing automated tests
- Playwright - interacting with the website
- Pytest - running tests and checking results
- SQLite and SQL - validating saved order data
- Git and GitHub - version control
- GitHub Actions - automated test execution
- pytest-html - generating HTML test reports

## Automated Tests

### AUTO-001: Homepage Smoke Test
File: tests/test_orders_ui.py

Checks that the homepage opens, returns HTTP 200,
and displays visible content.

### AUTO-002: Create an Order
File: tests/test_create_order.py

Creates an order using Playwright and checks
the displayed order information, including
the remaining balance.

### AUTO-003: Database Validation
File: tests/test_orders_database.py

Creates an order through the website and uses SQL
to verify that the correct information was
saved in the SQLite database.

## Automatic Test Setup

The tests use a Pytest fixture in tests/conftest.py.

The fixture automatically:
- Creates a temporary SQLite database
- Starts OrderSprout
- Waits until the application is ready
- Provides the server address to the tests
- Stops the server after testing

## Running Tests Locally

The QA Lab and OrderSprout must be in sibling folders,
and OrderSprout must have its own Python environment.

Activate the QA Lab environment:

    source .venv/bin/activate

Install the QA dependencies if needed:

    python -m pip install -r requirements.txt
    python -m playwright install chromium

Run all tests:

    python -m pytest tests/ -v

Generate an HTML report:

    python -m pytest tests/ -v --html=reports/test-report.html --self-contained-html

Open the report on macOS:

    open reports/test-report.html

## GitHub Actions (CI)

GitHub Actions runs the automated test suite when
changes are pushed to main or a pull request
targets main.

The workflow:
1. Downloads the QA Lab and OrderSprout
2. Sets up Python
3. Installs the dependencies
4. Installs Chromium
5. Runs the tests
6. Uploads an HTML test report

Workflow file: .github/workflows/qa-tests.yml

All three automated tests passed in the verified
GitHub Actions run on 28 November 2026.

## SQL Practice

The sql/check_orders.sql file contains an SQL
query for reading orders and calculating
outstanding payment amounts.

## What I Learned

- Writing automated browser tests
- Checking expected and actual results
- Using SQL to validate database information
- Investigating test failures
- Using Git branches and pull requests
- Automating test environment setup
- Running tests with GitHub Actions

## Next Steps

- Add more order-management test cases
- Test invalid inputs and payment calculations
- Expand SQL validation
- Explore AI-assisted test design and review

## Project Status

Ongoing personal learning project.

AI-assisted testing has not yet been implemented.



## AI-Assisted QA Testing

### AI-001: AI-Generated Payment Validation

File: tests/test_ai_generated_payment.py

This test integrates a local Qwen 2.5 (1.5B)
language model through Ollama's HTTP API.

The AI generates payment amounts for three
scenarios:

- Invalid payment
- Fully paid order
- Partially paid order

Python validates the AI-generated data.
Playwright executes the tests against OrderSprout.
SQL verifies the saved database records.

### Running the AI Test

Requirements:
- Ollama installed and running
- Qwen 2.5 (1.5B) downloaded locally
- Python test environment configured

Download the model:

    ollama pull qwen2.5:1.5b

Run the test:

    RUN_LOCAL_AI=1 python -m pytest tests/test_ai_generated_payment.py -v -s

The AI test is skipped by default when
RUN_LOCAL_AI is not set to 1.

This keeps the standard GitHub Actions
test suite independent of the local AI model.

### Current Limitations

The AI generates test inputs for predefined
scenarios. It does not autonomously discover
bugs or determine application correctness.

Model-generated values may vary or fail
validation. Human-defined assertions are
used to verify the application's behavior.



## AI-002: AI-Assisted Test Failure Analysis

Files:
- ai-testing/demo_failure_test.py
- ai-testing/analyze_failure.py
- ai-testing/failure-analysis.md
- ai-testing/ai-analysis-review.md

This experiment uses a deliberately failing
Pytest demonstration to investigate how a
local AI model explains test failures.

The Python analyzer:

1. Executes a demonstration test with Pytest.
2. Captures the failure output.
3. Sends the failure and test source to Ollama.
4. Requests a root-cause analysis from Qwen.
5. Generates a Markdown debugging report.

### Run the analyzer

Start Ollama, then run:

    python ai-testing/analyze_failure.py

### Findings

The initial AI response contained factual
errors and reversed the expected and actual
values.

After improving the prompt and providing
source code, the model correctly identified
the root cause.

The AI's suggested correction was still
incomplete.

### Limitation

This exercise analyses a deliberately
failing Python test. It does not demonstrate
a real defect in the OrderSprout application.

AI-generated conclusions require human
verification.
