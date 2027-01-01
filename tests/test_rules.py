import csv
from collections import Counter
from pathlib import Path

import pytest

from stranded_guest.rules import AGENTS, ALLOWED_TOOLS, SafetySign, TicketType, may_call, ticket_type

ROOT = Path(__file__).parent.parent
SORTED = list(csv.DictReader((ROOT / "rules/ticket-sort.csv").open()))
SOURCE = next((ROOT / "data").glob("Lisbon Stranded Guest Tickets*.csv"), None)


@pytest.mark.parametrize("sign", SafetySign)
@pytest.mark.parametrize("wants_refund", [True, False])
def test_any_safety_sign_goes_to_a_human(sign, wants_refund):
    assert ticket_type({sign}, wants_refund) is TicketType.SAFETY


def test_safety_tickets_can_only_be_handed_off():
    assert ALLOWED_TOOLS[TicketType.SAFETY] == {"handoff_to_safety_agent"}
    assert not may_call(TicketType.SAFETY, "issue_refund")
    assert not may_call(TicketType.SAFETY, "hold_booking")


def test_no_agent_can_give_both_remedies():
    for tools in ALLOWED_TOOLS.values():
        assert not {"issue_refund", "hold_booking"} <= tools


def test_every_ticket_is_sorted_once():
    assert [r["ticket_id"] for r in SORTED] == [f"LIS-TKT-{n:04d}" for n in range(1, 61)]
    assert Counter(r["ticket_type"] for r in SORTED) == {"rebooking": 34, "refund": 20, "safety": 6}


@pytest.mark.parametrize("row", SORTED, ids=lambda r: r["ticket_id"])
def test_sorted_row_follows_the_rules(row):
    signs = {SafetySign(s) for s in row["safety_signs"].split(";") if s}
    kind = ticket_type(signs, wants_refund=row["guest_requested"] == "refund")
    assert row["ticket_type"] == kind
    assert row["agent"] == AGENTS[kind]


@pytest.mark.skipif(SOURCE is None, reason="guest data is kept out of Git")
def test_sort_matches_expected_outcomes():
    expected = {r["ticket_id"]: r["expected_outcome"] for r in csv.DictReader(SOURCE.open())}
    assert {r["ticket_id"]: r["ticket_type"] for r in SORTED} == expected
