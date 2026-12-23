"""Rules for signing up hackathon teams."""

MIN_MEMBERS = 3
MAX_MEMBERS = 5
SIGNUP_CLOSES_HOURS_BEFORE = 48
GRACE_HOURS = 24


def can_register(members: int, has_designer: bool, hours_before_start: int) -> bool:
    """Return True if a new team is allowed to register.

    A team needs 3 to 5 members and at least one designer,
    and sign-up closes 48 hours before the hackathon starts.
    """

    if type(members) is not int:
        raise TypeError("members must be an integer")

    if type(has_designer) is not bool:
        raise TypeError("has_designer must be a boolean")

    if type(hours_before_start) is not int:
        raise TypeError("hours_before_start must be an integer")

    if members < 0:
        raise ValueError("members cannot be negative")

    if hours_before_start < SIGNUP_CLOSES_HOURS_BEFORE:
        return False

    if not has_designer:
        return False

    return MIN_MEMBERS <= members <= MAX_MEMBERS


def team_status(members: int, hours_since_drop: int) -> str:
    """Return a team's status after a member drops out.

    "active"    the team still has enough members
    "waiting"   the team is short, and its 24 hours to replace her are not over
    "cancelled" the team is short, and its 24 hours are over
    """

    if type(members) is not int:
        raise TypeError("members must be an integer")

    if type(hours_since_drop) is not int:
        raise TypeError("hours_since_drop must be an integer")

    if members < 0 or hours_since_drop < 0:
        raise ValueError("Invalid team status values")

    if members >= MIN_MEMBERS:
        return "active"

    if hours_since_drop < GRACE_HOURS:
        return "waiting"

    return "cancelled"
