# Acceptance Scenarios – Movie Ticket Booking

The executable version of these scenarios is `features/booking.feature`,
automated by `test_booking_acceptance.py` (pytest-bdd) through the
Application Driver in `drivers/booking_driver.py`.

| # | Scenario | Type | Business rule(s) |
|---|----------|------|------------------|
| 1 | Adult customer books tickets successfully | Success | 1, 2, 3, 4 |
| 2 | Customer aged exactly 13 books the last remaining seats | Success (boundary) | 1, 3, 4 |
| 3 | Underage customer cannot book tickets | Failure | 1 |
| 4 | Booking zero tickets is rejected | Failure | 2 |
| 5 | Booking a negative number of tickets is rejected | Failure | 2 |
| 6 | Customer cannot book more tickets than available seats | Failure | 3 |
| 7 | Sold-out movie cannot accept additional bookings | Failure | 5 |

```gherkin
Feature: Movie Ticket Booking

Scenario: Adult customer books tickets successfully
  Given a movie has 20 available seats
  And a customer is 25 years old
  When the customer books 2 tickets
  Then the booking is successful
  And 18 seats remain available

Scenario: Customer aged exactly 13 books the last remaining seats
  Given a movie has 3 available seats
  And a customer is 13 years old
  When the customer books 3 tickets
  Then the booking is successful
  And 0 seats remain available

Scenario: Underage customer cannot book tickets
  Given a movie has 20 available seats
  And a customer is 12 years old
  When the customer books 1 ticket
  Then the booking is rejected with "Customer does not meet age requirement"
  And 20 seats remain available

Scenario: Booking zero tickets is rejected
  Given a movie has 20 available seats
  And a customer is 25 years old
  When the customer books 0 tickets
  Then the booking is rejected with "Invalid ticket quantity"
  And 20 seats remain available

Scenario: Booking a negative number of tickets is rejected
  Given a movie has 20 available seats
  And a customer is 25 years old
  When the customer books -3 tickets
  Then the booking is rejected with "Invalid ticket quantity"
  And 20 seats remain available

Scenario: Customer cannot book more tickets than available seats
  Given a movie has 5 available seats
  And a customer is 30 years old
  When the customer books 6 tickets
  Then the booking is rejected with "Not enough seats available"
  And 5 seats remain available

Scenario: Sold-out movie cannot accept additional bookings
  Given a movie has 10 available seats
  And the movie has been sold out
  And a customer is 25 years old
  When the customer books 1 ticket
  Then the booking is rejected with "Movie sold out"
  And 0 seats remain available
```
