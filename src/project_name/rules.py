"""Business rules. No AI here, so the same data always gives the same answer."""

from datetime import date

from .reader import Request


def open_requests(requests: list[Request]) -> list[Request]:
    """Everything not finished, soonest due date first."""
    return sorted((r for r in requests if r.status == "open"), key=lambda r: (r.due, r.id))


def is_overdue(request: Request, today: date) -> bool:
    """Late means open and past its due date. Due today is not late."""
    return request.status == "open" and request.due < today
