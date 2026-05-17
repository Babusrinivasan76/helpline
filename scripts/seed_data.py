"""Seed the in-memory store with demo orgs, users, and tickets."""

from __future__ import annotations

from core.models import Ticket, User
from db import TicketRepo, UserRepo, get_connection


def seed() -> None:
    conn = get_connection()
    users = UserRepo(conn)
    tickets = TicketRepo(conn)

    users.add(User(id="usr_1", email="agent@acme.test", org_id="org_acme", is_agent=True))
    tickets.add(Ticket(id="tkt_1", org_id="org_acme", subject="Login broken", body="cannot sign in"))
    tickets.add(Ticket(id="tkt_2", org_id="org_acme", subject="Billing question", body="invoice wrong"))
    print("seeded 1 user, 2 tickets")


if __name__ == "__main__":
    seed()
