# Python–MySQL Student Lookup (Demo)

Focused demonstration repository for the student lookup feature using PHP, Flask, PyMySQL and MySQL/MariaDB.

## Contents
- `database/`: focused nine-table schema and synthetic sample records.
- `pymysql_examples/`: CRUD with parameterized PyMySQL statements.
- `sqlalchemy_examples/`: CRUD using SQLAlchemy ORM.
- `tests/`: HTTP smoke tests for the Flask search endpoint.
- `php_integration/`: notes for adding sanitized PHP integration code.

## Setup
1. Create a disposable local MariaDB/MySQL database.
2. Run `database/schema.sql`, then `database/sample_data.sql`.
3. Create a virtual environment and install `pip install -r requirements.txt`.
4. Copy `.env.example` to `.env`, then enter local test credentials.
5. Run CRUD examples from the repository root.
6. Start the Flask API separately and run `python -m unittest discover -s tests -v`.

## Synthetic cases
`DEMO1001` has no violations. `DEMO1002` has three synthetic violation rows.

## Important
This is a focused demo subset, not a complete production backup. No real student data, account hashes, API keys or production passwords should be committed. Review the Flask response contract and database constraints against the deployed application before describing these files as production-ready.
