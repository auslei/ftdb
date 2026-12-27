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

## Broker list

The list is in `data/brokers.csv`. Edit it there, then run `init_db.py` again.

- `market`: `AU` or `US`. This is the list the broker came from, not where its office is.
- `method`: `form`, `captcha_form`, `email`, `other`, or `unknown` (opt-out page not found yet).
- `priority`: 1 = do first, 3 = do last.
- `last_checked`: the day we looked at the broker's opt-out details. Blank means not checked yet.

`captcha_form` is only set where the source list mentions a captcha. Others may have one too.

## Emails

Templates are in `emails/`. Fill in the parts in `{{double brackets}}` and delete any line you don't need.

- `australia.md`: for brokers in the `AU` list.
- `us.md`: for brokers in the `US` list.
- `captcha_complaint.md`: goes to the broker, not the captcha company. For `{{regulator}}`, use the OAIC in Australia, or your state attorney general in the US.

Only send details the broker is likely to have already. Never send ID in the first email.

## Your rights

- **Australia:** the Privacy Act has no general right to make a company delete your data. You can ask to see it, ask to fix it, and opt out of direct marketing. Complaints go to the OAIC.
- **US:** rights depend on the state. California residents can use DROP, a free state service that sends one delete request to all registered brokers.

## Sources

- US: [opt-out-manual-2026](https://github.com/thumpersecure/opt-out-manual-2026) (public domain).
- Australia: the ACCC's March 2024 report on data firms, plus each company's own privacy page.
