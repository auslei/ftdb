# ftdb

An agent skill to get yourself off data broker lists.

## Plan

1. Form: the agent fills in the broker's removal form in a browser.
2. Form with a captcha: the agent logs the broker, tells you, and sends the broker a complaint.
3. Everything else: the agent sends a formal removal email.

## Set up

    python init_db.py

This makes `ftdb.sqlite`, with two tables: `brokers` and `requests`.
The database stays on your machine. Git ignores it, so your requests are never pushed.
