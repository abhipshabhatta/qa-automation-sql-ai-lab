
# QA Automation, SQL & AI Lab

A practical software quality assurance portfolio project
developed while studying Computer Science at EPITA.

## Project Objectives

- Automate web application testing with Python and Playwright
- Learn SQL database validation using SQLite
- Explore AI-assisted test design and review
- Practice Git, GitHub, and CI/CD workflows

## Application Under Test

OrderSprout, a personal Flask order-management web application.

The application and QA testing project are maintained
in separate repositories.

## Technologies

- Python
- Playwright
- Pytest
- SQLite (planned)
- Git and GitHub

## Automated Tests

### Homepage Smoke Test

File: tests/test_orders_ui.py

Checks:
- The homepage returns HTTP status 200.
- The webpage body is visible.

Test result: PASSED locally using Chromium on 25 November 2026.


## Running the Tests

The tests use OrderSprout, a separate Flask application.

### Requirements

- Python and the packages in requirements.txt
- Chromium installed through Playwright
- OrderSprout available in a sibling folder on Desktop
- A Python virtual environment inside OrderSprout

### Run All Tests

Activate the QA Lab virtual environment:

    source .venv/bin/activate

Run:

    python -m pytest tests/ -v

The test setup automatically starts OrderSprout
with a temporary SQLite database.

After the tests finish, the Flask server is stopped.

### Generate an HTML Report

    python -m pytest tests/ -v --html=reports/test-report.html --self-contained-html

Open the report:

    open reports/test-report.html

### Current Test Coverage

- Homepage smoke test
- Create order and verify displayed information
- Create order and validate database values using SQL

The project is still in development.
Additional tests and GitHub Actions are planned.


## Current Status

Work in progress.

## Notes

Automated tests currently require OrderSprout
to be running locally.

SQL validation and AI-assisted testing will be
implemented in future feature branches.
