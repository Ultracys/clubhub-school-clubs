"""Small domain model for the ClubHub registration feature."""

from dataclasses import dataclass, field


@dataclass
class Club:
    name: str
    capacity: int
    members: list[str] = field(default_factory=list)
    waiting_list: list[str] = field(default_factory=list)

    @property
    def free_seats(self) -> int:
        return self.capacity - len(self.members)


class ClubHub:
    """Keeps club membership rules in one place."""

    MAX_CLUBS_PER_STUDENT = 2

    def __init__(self, clubs: dict[str, Club]):
        self.clubs = clubs
        self.student_clubs: dict[str, set[str]] = {}
        self.guardian_messages: list[str] = []

    def reserve_seat(self, student_id: str, club_name: str) -> str:
        if club_name not in self.clubs:
            return "club_not_found"

        joined = self.student_clubs.setdefault(student_id, set())
        if club_name in joined:
            return "already_joined"
        if len(joined) >= self.MAX_CLUBS_PER_STUDENT:
            return "club_limit_reached"

        club = self.clubs[club_name]
        if student_id in club.waiting_list:
            return "already_waiting"
        if club.free_seats == 0:
            club.waiting_list.append(student_id)
            return "waiting_listed"

        club.members.append(student_id)
        joined.add(club_name)
        self.guardian_messages.append(
            f"Student {student_id} joined {club_name}."
        )
        return "reserved"

