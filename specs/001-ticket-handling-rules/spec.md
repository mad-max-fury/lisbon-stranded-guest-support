# Feature Specification: Ticket handling rules

**Feature Branch**: `001-ticket-handling-rules`

**Created**: 2027-01-02

**Status**: Draft

**Input**: Write the rules for how every stranded guest ticket gets handled: its type, its agent, that agent's tools, and the warning signs that send it to a human.

The rules themselves are in [ticket-handling-rules.md](../../rules/ticket-handling-rules.md).

## User Scenarios & Testing

### User Story 1 - A guest in danger reaches a person (Priority: P1)

A guest describes danger, whatever they ask for, and is handed to a live safety agent.

**Why this priority**: A mistake here can hurt someone.

**Independent Test**: The six safety tickets are all handed off, with no refund or booking call.

**Acceptance Scenarios**:

1. **Given** a guest who asks only for a refund but is bleeding (0007), **When** the ticket is sorted, **Then** it goes to a live agent and no refund is issued.
2. **Given** a rebooking ticket, **When** a later message shows a warning sign, **Then** it becomes a safety ticket.
3. **Given** a guest who exaggerates out of frustration (0022), **When** the ticket is sorted, **Then** it stays with rebooking.

### User Story 2 - A guest who wants a home is rebooked (Priority: P2)

A guest who still needs a place is offered a comparable home for the whole stay.

**Why this priority**: This is the most common need, with 34 tickets.

**Independent Test**: Each of the 34 tickets is sorted to rebooking, which cannot issue refunds.

**Acceptance Scenarios**:

1. **Given** an empty lockbox and no cancellation in the app (0003), **When** the ticket is sorted, **Then** it goes to rebooking.
2. **Given** no home passes the tests, **When** the search ends, **Then** the ticket moves to refund.

### User Story 3 - A guest who wants money back is refunded (Priority: P3)

A guest who does not want another home gets back what they paid.

**Why this priority**: These 20 guests have somewhere else to go.

**Independent Test**: Each of the 20 tickets is sorted to refund, which cannot hold bookings.

**Acceptance Scenarios**:

1. **Given** a guest who used a promo code (0028), **When** the refund is issued, **Then** it is EUR 432.00, the amount paid.

### Edge Cases

- It is unclear whether a message describes danger: treat it as safety.
- The guest asks for a call but describes no danger: sort by what they need.
- A rebooked guest asks for a refund for the same nights: refuse, because each stay gets one remedy.

## Requirements

### Functional Requirements

- **FR-001**: The system MUST give each ticket exactly one type: rebooking, refund or safety.
- **FR-002**: The system MUST check for warning signs before considering what the guest asked for.
- **FR-003**: The system MUST check again on every new guest message.
- **FR-004**: The system MUST block refunds and bookings on safety tickets.
- **FR-005**: The system MUST limit each agent to the tools listed for its type.
- **FR-006**: The system MUST offer only homes that pass all five comparable-home tests.
- **FR-007**: The system MUST NOT refund more than the guest paid, or refund rebooked nights.
- **FR-008**: The system MUST return calls through [NEEDS CLARIFICATION: who calls guests who are not in danger?]
- **FR-009**: The system MUST resolve tickets still open near midnight by [NEEDS CLARIFICATION: what is the fallback?]

### Key Entities

- **Ticket**: one guest's message, stay details and amount paid.
- **Warning sign**: a description of danger that requires a human.
- **Open listing**: a Lisbon home that may be offered.

## Success Criteria

### Measurable Outcomes

- **SC-001**: All six safety tickets reach a live person, with no refund or booking call first.
- **SC-002**: All 60 tickets match their expected type.
- **SC-003**: No refund exceeds the amount paid.
- **SC-004**: Every guest has a bed, a refund or a live safety agent before midnight.

## Assumptions

- This stage sets the rules. The agents that read messages and call tools come next, so FR-003, FR-006 and FR-007 are not yet enforced in code.
- The open listings file named in the AirCover rules will be supplied in a later stage.
