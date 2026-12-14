from clubhub import Club, ClubHub


def make_hub(capacity=2):
    return ClubHub({"Robotics": Club("Robotics", capacity)})


def test_student_reserves_an_available_seat():
    hub = make_hub()

    result = hub.reserve_seat("S001", "Robotics")

    assert result == "reserved"
    assert hub.clubs["Robotics"].members == ["S001"]
    assert hub.guardian_messages == ["Student S001 joined Robotics."]


def test_club_never_exceeds_its_capacity():
    hub = make_hub(capacity=1)

    first = hub.reserve_seat("S001", "Robotics")
    second = hub.reserve_seat("S002", "Robotics")

    assert first == "reserved"
    assert second == "waiting_listed"
    assert hub.clubs["Robotics"].members == ["S001"]
    assert hub.clubs["Robotics"].waiting_list == ["S002"]


def test_student_cannot_join_more_than_two_clubs():
    hub = ClubHub(
        {
            "Robotics": Club("Robotics", 5),
            "Art": Club("Art", 5),
            "Chess": Club("Chess", 5),
        }
    )
    hub.reserve_seat("S001", "Robotics")
    hub.reserve_seat("S001", "Art")

    assert hub.reserve_seat("S001", "Chess") == "club_limit_reached"


def test_duplicate_join_is_rejected():
    hub = make_hub()
    hub.reserve_seat("S001", "Robotics")

    assert hub.reserve_seat("S001", "Robotics") == "already_joined"


def test_unknown_club_is_rejected():
    hub = make_hub()

    assert hub.reserve_seat("S001", "Cooking") == "club_not_found"


def test_student_is_not_added_to_waiting_list_twice():
    hub = make_hub(capacity=0)
    hub.reserve_seat("S001", "Robotics")

    assert hub.reserve_seat("S001", "Robotics") == "already_waiting"
    assert hub.clubs["Robotics"].waiting_list == ["S001"]

