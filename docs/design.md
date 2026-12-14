# ClubHub Design

## Reserve seat contract

**Input:** student ID and club name.

**Success:** `reserved`, the club member count increases by one, and a guardian message is recorded.

**Possible results:**

- `waiting_listed` when the club is full
- `club_limit_reached` when the student already has two clubs
- `already_joined` when the student is already a member
- `club_not_found` when the club name is unknown

## Approved change CR-01

The original full-club result was rejection. CR-01 changes Registration so a student is placed on a waiting list instead. The requirements, design, implementation, and test plan all cover this change.
