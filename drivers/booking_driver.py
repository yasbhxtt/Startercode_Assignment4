"""Application Driver Layer for the Movie Ticket Booking System.

The acceptance tests (step definitions) talk ONLY to this driver, using
business language ("a movie with N seats", "customer books N tickets").
The driver is the only place that knows about the implementation:
Movie, Customer, BookingSystem and the shape of the result dictionary.

If the implementation changes (e.g. BookingSystem raises exceptions, or
booking moves behind a REST API / CLI), only this file needs to change -
the Given/When/Then scenarios stay exactly the same.
"""
from movie_booking.booking_system import BookingSystem
from movie_booking.customer import Customer
from movie_booking.movie import Movie


class BookingDriver:
    def __init__(self):
        self._system = BookingSystem()
        self._movie = None
        self._customer = None
        self._last_result = None

    # ---- Arrange (Given) -------------------------------------------------
    def create_movie(self, title, seats):
        self._movie = Movie(title, seats)

    def create_customer(self, name, age):
        self._customer = Customer(name, age)

    def sell_out_movie(self):
        """Fill every remaining seat through the real booking path."""
        remaining = self._movie.available_seats
        if remaining > 0:
            result = self._system.book_ticket(Customer("Earlier Buyer", 30),
                                              self._movie, remaining)
            assert result["success"], "setup failed: could not sell out movie"

    # ---- Act (When) ------------------------------------------------------
    def book_tickets(self, count):
        self._last_result = self._system.book_ticket(self._customer, self._movie, count)
        return self._last_result

    # ---- Query (Then) ----------------------------------------------------
    def booking_succeeded(self):
        return bool(self._last_result and self._last_result["success"])

    def rejection_reason(self):
        return None if self.booking_succeeded() else self._last_result["message"]

    def tickets_booked(self):
        return self._last_result.get("tickets", 0) if self._last_result else 0

    def available_seats(self):
        return self._movie.available_seats
