# QA Bootcamp: Week 3 starter

This is your starting point for Week 3. Create your own copy with **Use this template**, then clone your copy.

## What's in here

| Folder | What it's for |
|---|---|
| `data/` | `shop.db`, a SQLite database for an online hardware shop (customers, products, orders, order_items). |
| `sql/` | Your SQL queries go here. |
| `python_basics/` | Your Python practice scripts go here. |
| `src/` | Code you will test: `chatbot/` (a returns-policy chatbot) and `agent/` (a customer-support agent). Treat both as black boxes: test them through their functions and don't read their code. |
| `tests/` | Your pytest tests. `test_setup.py` checks your environment is ready. |

## You need

Python 3.9 or newer. Check with `python3 --version` (on Windows: `python --version`).

## Set up

Create a virtual environment in the project folder:

```bash
python3 -m venv venv
```

Activate it.

Mac or Linux:

```bash
source venv/bin/activate
```

Windows:

```
venv\Scripts\activate
```

Install the packages:

```bash
pip install -r requirements.txt
```

## Run the tests

```bash
pytest
```

You should see `1 passed`. Because `pytest.ini` puts `src` on the path, your tests can import the code directly:

```python
from chatbot import ask, all_answers
from agent import run_agent
```
## Day 12 – SQL Data Quality and Python

### SQL Data Quality

Created `sql/data-quality.sql` containing five SQL queries to validate database data quality. The queries check for potential data issues such as missing values, invalid records, and inconsistencies in the database.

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

```bash
python src/profile_validator.py
```

Expected output:

```text
User 1: True
User 2: False
User 3: False
```

The implementation demonstrates how Python handles missing dictionary keys compared with TypeScript optional chaining and nullish coalescing.


## Running tests

Run the regression tests in the `tests/` directory:

```bash
pytest
```

Run today's AI evaluation experiments separately:

```bash
pytest experiments/
```


## Capstone Testing

### Running the tests

1. Create a virtual environment:
   `python -m venv venv`
2. Activate it:
   `.\venv\Scripts\Activate.ps1`
3. Install dependencies:
   `pip install -r requirements.txt`
4. Run all tests:
   `pytest -v`
5. View expected failure reasons:
   `pytest -rx`

### Test coverage

| Test file | Coverage |
|---|---|
| `tests/test_agent.py` | Agent tool selection, cancellations, refunds and status enquiries. |
| `tests/test_capstone_ai.py` | Capstone AI agent cancellation and unauthorised refund scenarios. |
| `tests/test_capstone_db.py` | Database customer references, duplicate emails and order quantities. |
| `tests/test_setup.py` | Basic project setup checks. |

### Known defects and expected failures

Tests marked with `pytest.mark.xfail(strict=True)` document known defects:

- Order 1002: repeated order lookups and unexpected emails during cancellation.
- Order 2002: unexpected refund when cancellation is requested for a delivered order.
- Order 1003: cancellation attempted during a status-only enquiry.
- Some orders reference customers that do not exist.
- Some customer email addresses are duplicated.
- Some order items have zero or negative quantities.

The `strict=True` setting makes pytest fail if an expected failure unexpectedly passes. This alerts us that a known defect may have been fixed and its test should be reviewed.

### Chatbot repeatability experiment

The chatbot experiment is outside the automated test suite because it evaluates response consistency.

Run it with:

`$env:PYTHONPATH = "$PWD\src"`
`python experiments/chatbot_repeatability.py`

It checks five scenarios, with five attempts per scenario. Its criteria are manually defined and are not verified against an independent returns policy.

### Continuous Integration

GitHub Actions runs the automated test suite whenever code is pushed. Its configuration is stored in `.github/workflows/tests.yml`.

