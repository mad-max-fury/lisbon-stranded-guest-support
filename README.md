# Lisbon stranded guest support

Rules for handling 60 tickets from guests who could not check in to their Lisbon stay on 16 November 2026. Later stages build the support agents on top of them.

**Start here: [Ticket handling rules](rules/ticket-handling-rules.md)**

| Ticket type | Agent | Tickets |
|---|---|---|
| Rebooking | `rebooking_agent` | 34 |
| Refund | `refund_agent` | 20 |
| Safety | `safety_agent`, which hands off to a live person | 6 |

A guest in danger always reaches a person, and never gets an automatic refund.

## What's here

- [rules/ticket-handling-rules.md](rules/ticket-handling-rules.md): which agent takes each ticket, its tools, and when a human steps in
- [rules/ticket-sort.csv](rules/ticket-sort.csv): all 60 tickets, sorted, with reasons
- [src/stranded_guest/rules.py](src/stranded_guest/rules.py): the sorting order and tool limits as code
- [specs/001-ticket-handling-rules/spec.md](specs/001-ticket-handling-rules/spec.md): the Spec Kit spec

## Run the tests

```bash
uv run pytest
```

The guest tickets and AirCover file are not in this repo because the tickets hold names, messages and payment amounts. Put both in `data/` to also check the sort against the tickets' expected outcomes. Without them, that one test is skipped.
