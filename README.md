# Marsel Bulatov | Manual QA portfolio

A small online shop with a deliberately faulty checkout. All data is synthetic. These are learning exercises prepared with AI assistance, not production incidents.

| Area | Work sample | What to look for |
|---|---|---|
| Web and mobile | [Checkout test cases](checkout.md) | Boundary values, repeated taps and recovery after a timeout |
| REST API | [Postman collection](orders.postman_collection.json) · [Local fixture](server.py) | Status codes and response fields for existing and missing orders |
| SQL | [Payment reconciliation](payments.sql) · [Defect report](bug.md) | Duplicate captures, refunds, and incorrect totals |

## Reproduce locally
Use Python 3 and SQLite 3. No external service, account or API key is needed.

1. Run `python3 server.py` in this folder. The read-only fixture listens on 127.0.0.1:8765.
2. In another terminal run `python3 check_api.py`. Expect four passing checks. Alternatively import the collection into Postman and run both requests twice. Stop the fixture with Ctrl+C.
3. Run `sqlite3 :memory: < payments.sql`. Compare the output with [expected rows](expected.txt). Order 104 is the refund control.

The Python checks and SQLite query are executable. The client scenarios are a test plan. The Postman collection is provided for manual import.

For a network-free check run `python3 offline_test.py`. It exercises the real request handler with in-memory streams, without testing the TCP connection.
