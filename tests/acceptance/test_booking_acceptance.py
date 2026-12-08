"""Automated acceptance tests (Given/When/Then) for the booking feature.

Scenarios live in features/booking.feature (plain-English Gherkin).
These step definitions only translate the English steps into calls on the
Application Driver - they never touch Movie/Customer/BookingSystem directly.
"""
import pytest
from pytest_bdd import given, parsers, scenarios, then, when

from drivers.booking_driver import BookingDriver

scenarios("features/booking.feature")


@pytest.fixture
def driver():
    return BookingDriver()


# ---------------- Given ----------------
@given(parsers.parse("a movie has {seats:d} available seats"))
def movie_with_seats(driver, seats):
    driver.create_movie("The Batman", seats)


@given(parsers.parse("a customer is {age:d} years old"))
def customer_of_age(driver, age):
    driver.create_customer("Test Customer", age)


@given("the movie has been sold out")
def movie_sold_out(driver):
    driver.sell_out_movie()


# ---------------- When -----------------
@when(parsers.re(r"the customer books (?P<count>-?\d+) tickets?"),
      converters={"count": int})
def customer_books(driver, count):
    driver.book_tickets(count)


# ---------------- Then -----------------
@then("the booking is successful")
def booking_successful(driver):
    assert driver.booking_succeeded(), f"expected success, got: {driver.rejection_reason()}"


@then(parsers.parse('the booking is rejected with "{reason}"'))
def booking_rejected(driver, reason):
    assert not driver.booking_succeeded(), "expected the booking to be rejected"
    assert driver.rejection_reason() == reason


@then(parsers.parse("{seats:d} seats remain available"))
def seats_remaining(driver, seats):
    assert driver.available_seats() == seats
