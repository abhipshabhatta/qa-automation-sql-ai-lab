
# Test Summary - OrderSprout

## What I tested

I used Python, Playwright and Pytest to check whether
the OrderSprout homepage opens successfully.

## Why I tested it

Before testing features such as adding or editing orders,
I wanted to make sure the application was running and
that Playwright could access it.

## Test details

Test ID: AUTO-001
Test name: test_ordersprout_homepage
Test type: Smoke test
Browser: Chromium
Test date: 27 November 2026

## What I expected

- The homepage should open.
- The server should return HTTP status 200.
- The page body should be visible.

## What happened

The homepage opened successfully.
The server returned HTTP 200.
The page body was visible.

Result: PASS

## Execution results

Total tests: 1
Passed: 1
Failed: 0

## What I learned

I learned how Playwright opens a browser and visits a
website. I also learned how to use assertions to check
whether the actual result matches the expected result.

Pytest generated an HTML report showing the test result.

## Limitations

This test only checks whether the homepage loads.
It does not verify order creation, payments, editing
or database information.



## AUTO-002 - Create an order

### What I wanted to check

I wanted to check whether a user could create
an order and see the correct information on
the homepage.

### Test data

Customer: A unique QA test customer
Item: Birthday cake
Delivery date: 15 December 2026
Status: New
Total: €50.00
Paid: €10.00
Expected remaining amount: €40.00

### How I tested it

I used Playwright to open the New Order form,
enter the order details, and save the order.

Then I checked that the correct order appeared
on the homepage with the expected amounts.

### Expected result

The order should be saved successfully.
The customer, item, total, paid amount and
remaining balance should be displayed correctly.

### Issue found during testing

The test initially passed, but failed when I
ran it again.

Playwright found two orders with the same
customer name, while my test expected only one.

I realized that the test was using the same
customer name on every execution.

### What I changed

I updated the test to generate a unique customer
name every time it runs.

This helps prevent the test from matching orders
created during previous executions.


### Actual result

The test initially failed when I ran it again
because it found two orders with the same customer name.

I updated the test to generate a unique customer name
for every execution.

After making this change, I ran the full test suite
three times. Both automated tests passed each time.

### Result

PASS - Verified on 27 November 2026.

### Test execution summary

Total automated tests: 2
Passed: 2
Failed: 0

Repeated full suite runs: 3
Successful runs: 3

### What I learned

I learned that an automated test can fail because
of the way the test is written, even when the
application is working correctly.

I also learned how to read an assertion error,
investigate the cause, and improve the test
so it can run repeatedly.


## AUTO-003 - Verify saved order using SQL

### What I wanted to check

I wanted to make sure that information entered through the OrderSprout website was correctly saved in the database.

### How I tested it

I used Playwright to create a new order for a chocolate cake.

Then I connected to the temporary SQLite test database using Python and ran an SQL query to find that order.

I checked the saved customer name, item, total amount, paid amount and order status.

### Test data

- Customer: Unique SQL test customer
- Item: Chocolate cake
- Total: €80.00
- Paid: €20.00
- Status: New

### Expected result

The database should contain the new order with the correct information.

### Actual result

The order was found in the test database, and all the checked values matched the expected results.

### Result

The SQL test passed individually, and the complete three-test suite also passed.

### Issue encountered

During the first complete test run, the homepage test failed because it tried to access port 5001 instead of the test server on port 5002.

I corrected the port number and ran the complete suite again. All three tests passed.

### What I learned

I learned how to use SQL to read information from a database and how to use Python assertions to check saved data.

I also learned how to investigate a connection error and correct the test configuration.

### Limitation

The tests currently require a locally running OrderSprout server and a matching test database path. Automatic setup and cleanup are planned.


## Automatic Test Environment Setup

### What I wanted to improve

Previously, I had to start OrderSprout manually
and copy the temporary database path between
Terminal windows.

I wanted to make the test process easier.

### What I changed

I created a conftest.py file using a Pytest fixture.

The fixture automatically:

- Creates a temporary SQLite database
- Starts the OrderSprout application
- Waits until the application is ready
- Shares the server address with the tests
- Stops the server after testing

### Test result

The three automated tests passed using the
new automatic setup.

### What I learned

I learned how Pytest fixtures can prepare
the test environment automatically.

This reduces manual setup and helps make
automated tests easier to repeat.



## AUTO-005 - Invalid Payment Validation

### What I wanted to check

I wanted to verify that OrderSprout rejects
a payment greater than the order total.

### Test data

- Item: Birthday cake
- Order total: €50.00
- Amount paid: €80.00
- Customer: Unique test customer

### How I tested it

I used Playwright to enter the order details
and submit the form.

I checked that the application displayed
the correct validation error.

Then I used SQL to confirm that the invalid
order was not saved in the database.

### Expected result

The application should display an error and
should not save the invalid order.

### Actual result

The expected error message appeared.

The SQL query returned zero saved orders
for the test customer.

### Result

PASS - Verified locally using Chromium.

### What I learned

I learned how to perform negative testing.

I also learned how to use SQL to check that
invalid information was not saved.



## AUTO-006 - Required Customer Name Validation

### What I wanted to check

I wanted to verify that an order cannot be
saved without a customer name.

### How I tested it

I used Playwright to enter valid order details
while leaving the customer name empty.

First, I checked that browser validation
recognized the missing required field.

Next, I temporarily removed the browser's
required restriction and submitted the form
to test Flask's server-side validation.

Finally, I used SQL to check whether the
invalid order was saved.

### Expected result

- The browser should reject the empty customer name.
- Flask should display the correct error message.
- The invalid order should not be saved.

### Actual result

The browser recognized the missing required field.

Flask displayed:
"Customer name is required."

The SQL query confirmed that no order was saved
for the unique test item.

### Result

PASS - Verified locally using Chromium.

### What I learned

I learned the difference between browser-side
and server-side validation.

I also learned why both are important and
how SQL can confirm that invalid data was not saved.



## AUTO-007 - Verify Order Updates Using SQL

### What I wanted to check

I wanted to make sure that changes made to an
existing order were correctly saved in SQLite.

### How I tested it

I used Playwright to create a new order for
a birthday cake costing €50, with €10 paid.

Then I opened the editing form, changed the
paid amount to €30 and changed the status
from New to In progress.

After saving, I used SQL to find the order
in the SQLite database.

### Expected result

- Total amount: €50
- Updated paid amount: €30
- Remaining balance: €20
- Updated status: In progress

### Actual result

The database contained the updated paid amount
of 3000 cents and the status In progress.

The total remained 5000 cents, and the calculated
remaining balance was 2000 cents.

### Result

PASS - Verified locally using Chromium.

### What I learned

I learned how to use Playwright to update an
existing record and SQL to verify the saved changes.

I also learned how to calculate and check the
remaining balance using the database values.



## AUTO-008 - SQL Order Statistics

### Objective

Verify that SQL correctly calculates order
statistics using controlled test data.

### Test data

- Maya: €50 total, €10 paid, New
- Alex: €80 total, €30 paid, In progress
- Sara: €40 total, €40 paid, Delivered

### Test steps

1. Create three orders using Playwright.
2. Query the SQLite database.
3. Count the orders using COUNT().
4. Calculate financial totals using SUM().
5. Filter the test records using WHERE.
6. Group orders by status using GROUP BY.

### Expected results

- Total orders: 3
- Total value: €170
- Total paid: €80
- Remaining balance: €90
- One order in each of the three statuses

### Actual results

All SQL assertions passed.

### Result

PASS - Verified locally using Chromium.

### What I learned

I practised SQL aggregate functions, filtering,
grouping, and automated database assertions.
