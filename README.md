# ClubHub

ClubHub is a small school-club registration project. It lets a student reserve an available seat, protects club capacity, limits each student to two clubs, notifies guardians, and places students on a waiting list when a club is full.

## Project approach

The project uses an Agile approach because the join feature can be delivered and reviewed in a short cycle. Any new request is checked against the agreed scope and needs approval from the Activities Coordinator.

## Version 1 scope

Included:

- School-account login
- Club list with free seats
- Join a club
- Guardian notification
- Waiting list for full clubs (approved change CR-01)

Not included:

- Payments
- Attendance taking

## Run the tests

```bash
python -m pip install -r requirements.txt
python -m pytest -q
```

## Design

- **Club catalogue:** shows clubs and free seats.
- **Registration:** checks rules and reserves a seat or adds the student to the waiting list.
- **Notification:** records the guardian message after a successful reservation.

More detail is available in the `docs` folder.

## Team

**Team name:** Nadi Code

- Hamad Al Dayel (`Ultracys`) - Product Owner, Developer, Tester, and QA Engineer
