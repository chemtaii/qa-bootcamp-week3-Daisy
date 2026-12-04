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