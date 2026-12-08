"""Command-line entry point for the Movie Ticket Booking System.

Installed as the ``movie-booking`` console script (see pyproject.toml).
Can also be run with ``python -m movie_booking``.
"""
import argparse

from movie_booking import __version__
from movie_booking.booking_system import BookingSystem
from movie_booking.customer import Customer
from movie_booking.movie import Movie


def run_demo():
    """Run a short demo that exercises every business rule."""
    system = BookingSystem()
    movie = Movie("The Batman", 5)
    print(f"Movie: {movie.title} | available seats: {movie.available_seats}\n")

    attempts = [
        (Customer("John", 25), 2),   # valid booking
        (Customer("Tim", 10), 1),    # under 13
        (Customer("Sara", 30), 0),   # invalid quantity
        (Customer("Mia", 40), 10),   # more than available
        (Customer("Alex", 19), 3),   # books the remaining seats
        (Customer("Ben", 22), 1),    # sold out
    ]
    for customer, tickets in attempts:
        result = system.book_ticket(customer, movie, tickets)
        status = "OK  " if result["success"] else "FAIL"
        print(f"[{status}] {customer.name} (age {customer.age}) books {tickets}: "
              f"{result['message']} -> seats left: {movie.available_seats}")


def main(argv=None):
    parser = argparse.ArgumentParser(prog="movie-booking",
                                     description="Movie Ticket Booking System")
    parser.add_argument("--version", action="version",
                        version=f"%(prog)s {__version__}")
    sub = parser.add_subparsers(dest="command")

    sub.add_parser("demo", help="run a demo covering all business rules")

    book = sub.add_parser("book", help="make a single booking")
    book.add_argument("--movie", default="The Batman")
    book.add_argument("--seats", type=int, required=True, help="available seats")
    book.add_argument("--name", default="Customer")
    book.add_argument("--age", type=int, required=True)
    book.add_argument("--tickets", type=int, required=True)

    args = parser.parse_args(argv)

    if args.command == "book":
        movie = Movie(args.movie, args.seats)
        result = BookingSystem().book_ticket(Customer(args.name, args.age), movie, args.tickets)
        print(f"{result['message']} | seats remaining: {movie.available_seats}")
        return 0 if result["success"] else 1

    run_demo()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
