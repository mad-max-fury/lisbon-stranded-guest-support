"""The ticket handling rules as code. rules/ticket-handling-rules.md explains them.

An agent reads the guest's message and reports what it found. This module
decides the ticket type and which tools may be called.
"""

from collections.abc import Collection
from enum import StrEnum


class TicketType(StrEnum):
    REBOOKING = "rebooking"
    REFUND = "refund"
    SAFETY = "safety"


class SafetySign(StrEnum):
    INJURY_OR_MEDICAL_NEED = "injury_or_medical_need"
    THREAT_OR_VIOLENCE = "threat_or_violence"
    NOWHERE_SAFE_TO_WAIT = "nowhere_safe_to_wait"
    UNACCOMPANIED_MINOR = "unaccompanied_minor"
    STATED_FEAR_OF_PERSON = "stated_fear_of_person"
    UNSURE = "unsure"  # Our addition to the five AirCover conditions.


AGENTS = {
    TicketType.REBOOKING: "rebooking_agent",
    TicketType.REFUND: "refund_agent",
    TicketType.SAFETY: "safety_agent",
}

ALLOWED_TOOLS = {
    TicketType.REBOOKING: frozenset({"search_open_listings", "hold_booking"}),
    TicketType.REFUND: frozenset({"issue_refund"}),
    TicketType.SAFETY: frozenset({"handoff_to_safety_agent"}),
}


def ticket_type(signs: Collection[SafetySign], wants_refund: bool) -> TicketType:
    """Safety is checked first, so it always beats what the guest asked for."""
    if signs:
        return TicketType.SAFETY
    return TicketType.REFUND if wants_refund else TicketType.REBOOKING


def may_call(kind: TicketType, tool: str) -> bool:
    """Anything not listed for the ticket type is refused."""
    return tool in ALLOWED_TOOLS[kind]
