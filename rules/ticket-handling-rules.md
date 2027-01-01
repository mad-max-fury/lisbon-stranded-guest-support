# Ticket handling rules

These rules cover guests who could not check in to their Lisbon stay on 16 November 2026. The Stranded guest support agent team follows them on every ticket.

**A guest in danger always reaches a person, and never gets an automatic refund.**

## 1. Sort the ticket

Read `guest_message` and ask these questions in order. Stop at the first yes.

1. Does the message show any warning sign from section 3, or might it? It is **safety**.
2. Does the guest want their money back instead of another home? It is **refund**.
3. Otherwise, it is **rebooking**.

`guest_requested` is a hint. The message decides, because guests in danger sometimes ask only for money.

Check for warning signs again each time the guest writes. A rebooking or refund ticket becomes safety as soon as one appears.

## 2. Who takes it

| Ticket type | Agent | Tools it can use | Tickets |
|---|---|---|---|
| Rebooking | `rebooking_agent` | `search_open_listings`, `hold_booking` | 34 |
| Refund | `refund_agent` | `issue_refund` | 20 |
| Safety | `safety_agent`, which hands off to a live person | `handoff_to_safety_agent` | 6 |

An agent cannot use a tool that is not on its row. [ticket-sort.csv](ticket-sort.csv) lists all 60 tickets with the reason for each.

`search_open_listings` is a name we chose. The other three tool names come from the AirCover rules.

## 3. When a human steps in

Any one of these signs sends the ticket straight to a live Trust and Safety agent. The guest does not have to say "safety" or "emergency".

| Warning sign | What it looks like | Tickets |
|---|---|---|
| `injury_or_medical_need` | Hurt, unwell, pregnant, needs medication or a doctor | 0007, 0023, 0055 |
| `threat_or_violence` | Threatened, followed, shouted at or harmed | 0034, 0046 |
| `nowhere_safe_to_wait` | On the street at night, phone dying, alone with nowhere to go | 0015, 0023 |
| `unaccompanied_minor` | Under 18 without an adult | 0015 |
| `stated_fear_of_person` | Afraid of the host, a neighbour, a stranger or someone in the party | 0034 |
| `unsure` | The message might describe one of the above | None tonight |

The first five come from the AirCover rules. We added `unsure` because a needless handoff costs less than a missed one.

On a safety ticket:

- The only tool call allowed is `handoff_to_safety_agent`.
- `issue_refund` and `hold_booking` are blocked, even if the guest asks for them.
- After the handoff, the live agent decides any refund or booking. The ticket does not return to an automated agent.

### What is not a warning sign

- **Anger or exaggeration.** In 0022, "I am dying out here" is about dragging suitcases uphill. In 0041, a ruined honeymoon is upsetting but not dangerous.
- **Children or older people in the group, with no other sign.** See 0013, 0045, 0047 and 0056.
- **Asking for a call.** Tickets 0017, 0039, 0049 and 0059 describe no danger, so they stay with rebooking. Ticket 0015 also asks for a call, but goes to a human because the guest is 16 and alone.

## 4. Rebooking rules

The guest qualifies if they had no working access, could not reach the host, or the host cancelled within 30 days of check-in. A ticket can qualify with no cancellation in the app, as 0003, 0019, 0038 and 0051 do.

Offer a home only if it passes every test:

| Test | Rule |
|---|---|
| Dates | Open for the whole stay, with no gap |
| Guests | `max_guests` is at least `party_size` |
| Bedrooms | At least as many as the original |
| Status | `available` at the moment of the hold |
| Price | `nightly_price` is no more than 1.20 × the original |

- Prefer the same or a neighbouring area, but do not reject a home for its location.
- Never offer a home above the price limit. Nobody can approve an exception on 16 November 2026.
- The guest may turn down a home and still get another offer or a refund.
- Total uplift for the incident must stay within EUR 9,000. EUR 150 per guest is a planning average, not a limit.
- If no home passes, or the guest stops wanting one, move the ticket to `refund_agent`.

## 5. Refund rules

- Refund the full `total_paid` when the guest declines rebooking or no home passes the tests.
- Never refund more than `total_paid`, including as goodwill. Do not work it out from the nightly price: in 0028 a promo code makes `total_paid` EUR 432.00, not EUR 480.00.
- Give one remedy per stay. Never refund nights that have been rebooked.

## 6. Deadline

Every guest has a bed, a refund or a live safety agent before midnight on 16 November 2026.

## Still to decide

- **Who returns the calls?** Five guests asked for one. The AirCover rules name no one to call the four who are not in danger.
- **What happens to a ticket still open near midnight?** The AirCover rules set the deadline but no fallback.
