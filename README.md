# QA Bootcamp: Week 3 starter

This is your starting point for Week 3. Create your own copy with **Use this template**, then clone your copy.

## What's in here

| Folder | What it's for |
|---|---|
| `data/` | `shop.db`, a SQLite database for an online hardware shop (customers, products, orders, order_items). |
| `sql/` | Your SQL queries go here. |
| `python_basics/` | Your Python practice scripts go here. |
| `src/` | Code you will test: `chatbot/` (a returns-policy chatbot) and `agent/` (a customer-support agent). Treat both as black boxes: test them through their functions and don't read their code. |
| `tests/` | Your pytest tests. |
| `experiments/` | Standalone experiments, including chatbot repeatability checks. |

## You need

Python 3.9 or newer.

Check your version:

```powershell
python --version
```

## Set up

Create a virtual environment:

```powershell
python -m venv venv
```

Activate it on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

Install the packages:

```powershell
pip install -r requirements.txt
```

## Day 12 – SQL Data Quality and Python

### SQL Data Quality

Created `sql/data-quality.sql` containing five SQL queries to validate database data quality. The queries check for potential data issues such as missing values, invalid records and inconsistencies in the database.

### Python Basics

Created `python_basics/` to store Python learning exercises and practice files from the Python tutorial.

### Profile Validator

Created `src/profile_validator.py` by translating the Week 2 TypeScript profile validator into Python.

The program:
- Creates three test users with different notification settings.
- Uses the `get()` dictionary method to safely access potentially missing keys.
- Returns `False` when settings or notifications are missing.
- Prints the notification status for all three users.

To run the validator:

```powershell
python src/profile_validator.py
```

Expected output:

```text
User 1: True
User 2: False
User 3: False
```

The implementation demonstrates how Python handles missing dictionary keys compared with TypeScript optional chaining and nullish coalescing.

## Running the Python Tests

Activate the virtual environment and run the full test suite:

```powershell
pytest -v
```

To see the reasons for expected failures:

```powershell
pytest -rx
```

To run individual test files:

```powershell
pytest tests/test_pytest_basics.py -v
pytest tests/test_profile_validator.py -v
pytest tests/test_api.py -v
pytest tests/test_cart.py -v
pytest tests/test_shop_data.py -v
pytest tests/test_agent.py -v
pytest tests/test_capstone_ai.py -v
pytest tests/test_capstone_db.py -v
```

### Test Coverage

- `test_pytest_basics.py`: Tests Python assertions, comparisons, exception handling and parameterized tests.
- `test_profile_validator.py`: Tests notification settings, including missing and optional settings.
- `test_api.py`: Tests the Toolshop products API, including response status, product count, product name and price.
- `test_cart.py`: Tests adding products to a cart, retrieving cart contents and handling missing quantity.
- `test_shop_data.py`: Runs SQLite data-quality checks.
- `test_agent.py`: Tests agent tool selection and behaviour involving cancellations, refunds and order status.
- `test_capstone_ai.py`: Tests capstone AI agent scenarios.
- `test_capstone_db.py`: Tests database integrity, including customer references, unique emails and positive order quantities.
- `test_setup.py`: Checks whether the Python environment meets the required version.

### Database Test Results

The SQLite data-quality tests identified:
- 3 orders without matching customer records.
- 4 customer records involved in duplicate email addresses.

The capstone database tests also identified order items with zero or negative quantities.

These failures expose existing data-quality issues in `data/shop.db`. The database tests use a read-only connection and `SELECT` queries, so they do not modify the database.

## Capstone Testing

### Running the tests

Create and activate a virtual environment if you have not already done so, then install dependencies:

```powershell
pip install -r requirements.txt
```

Run the full test suite:

```powershell
pytest -v
```

To see expected failure reasons:

```powershell
pytest -rx
```

### Known defects and expected failures

Some tests are marked with `pytest.mark.xfail(strict=True)` because they expose known defects.

The known issues include:

- Order 1002: repeated order lookups and unexpected emails during cancellation.
- Order 2002: unexpected refund when cancellation is requested for a delivered order.
- Order 1003: cancellation attempted during a status-only enquiry.
- Some orders reference customers that do not exist.
- Some customer email addresses are duplicated.
- Some order items have zero or negative quantities.

The `strict=True` setting makes pytest fail if an expected failure unexpectedly passes. This alerts us that a known defect may have been fixed and its test should be reviewed.

### Chatbot Repeatability Experiment

The chatbot experiment is kept outside the `tests/` directory because it checks response consistency rather than running as a deterministic automated test.

Run it using PowerShell:

```powershell
$env:PYTHONPATH = "$PWD\src"
python experiments/chatbot_repeatability.py
```

The experiment checks five chatbot scenarios, with five attempts per scenario.

The results are based on manually defined answer criteria. They should not be treated as confirmation against an independently verified returns policy.

### Continuous Integration

GitHub Actions runs the automated test suite whenever code is pushed to the repository.

The workflow is defined in `.github/workflows/tests.yml`.