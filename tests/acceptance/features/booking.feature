Feature: Movie Ticket Booking
  As a cinema customer
  I want to book tickets for a movie
  So that I have a guaranteed seat, subject to the cinema's business rules

  # Rule 1: customers must be at least 13
  # Rule 2: ticket quantity must be greater than zero
  # Rule 3: cannot book more tickets than available seats
  # Rule 4: successful bookings reduce the available seat count
  # Rule 5: sold-out movies cannot accept additional bookings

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
