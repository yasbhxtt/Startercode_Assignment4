# Assignment 4 Report – Packaging and Automated Acceptance Testing

**Course:** CSCN73010 – Software Quality III: Build and Release
**Student:** Yash Bhatt
**GitHub repository:** https://github.com/yasbhxtt/Startercode_Assignment4

---

## 1. Overview

The Movie Ticket Booking System starter repository was forked and extended to:

1. Be a distributable Python package configured with `pyproject.toml`, producing a
   source distribution (`.tar.gz`) and a wheel (`.whl`) that install and run in a
   clean virtual environment.
2. Have its five business rules verified by automated acceptance tests written in
   Given/When/Then (Gherkin) format, executed through an Application Driver Layer.

## 2. Task 1 – Packaging

### 2.1 pyproject.toml

| Section | Purpose |
|---------|---------|
| `[build-system]` | Declares setuptools (>=77) as the PEP 517 build backend so any front-end (`python -m build`, `pip`) can build the project in an isolated environment. |
| `[project]` | PEP 621 metadata: name `movie-booking-system`, version `1.0.0`, description, README, `requires-python >= 3.9`, SPDX license `MIT`, author, keywords, classifiers. No runtime dependencies – the app uses only the standard library. |
| `[project.optional-dependencies]` | `test` extra (`pytest`, `pytest-bdd`) so testers can run `pip install .[test]`. |
| `[project.scripts]` | Creates the `movie-booking` console command, mapped to `movie_booking.cli:main`. This is what makes the installed package *executable*. |
| `[tool.setuptools]` / `packages.find` | Uses the **src layout** (`package-dir = {"" = "src"}`), so tests can't accidentally import the un-installed source and only `movie_booking` is packaged (not tests or drivers). |
| `[tool.pytest.ini_options]` | Points pytest at `tests/` and adds `src` and the repo root to the import path. |

A `cli.py` module (with `demo` and `book` sub-commands) and `__main__.py` were added so
the package can be run as `movie-booking ...` or `python -m movie_booking ...`.

### 2.2 Commands used

```powershell
python -m pip install --upgrade build
python -m build                       # builds sdist + wheel into dist/
dir dist
python -m venv clean-env
.\clean-env\Scripts\Activate.ps1
pip list                              # shows only pip -> clean environment
pip install dist\movie_booking_system-1.0.0-py3-none-any.whl
movie-booking --version
movie-booking demo
movie-booking book --seats 20 --age 25 --tickets 2
deactivate
```

### 2.3 Artifacts

| Artifact | Type | Contents |
|----------|------|----------|
| `movie_booking_system-1.0.0.tar.gz` | Source distribution | Source code, `pyproject.toml`, README, PKG-INFO. pip builds it locally on install. |
| `movie_booking_system-1.0.0-py3-none-any.whl` | Wheel (built distribution) | Ready-to-install package. `py3-none-any` = pure Python 3, no ABI, any platform. Installs without a build step. |

Both artifacts were installed into fresh virtual environments and executed successfully.

### 2.4 Screenshots

> **Screenshot 1 – Build process** (`python -m build` ending in "Successfully built ...")

> **Screenshot 2 – Generated artifacts** (`dir dist`)

> **Screenshot 3 – Installation in clean environment** (`pip list` showing only pip, then `pip install ...whl`)

> **Screenshot 4 – Successful execution** (`movie-booking --version`, `movie-booking demo`)

## 3. Task 2 – Automated Acceptance Testing

### 3.1 Acceptance criteria

| # | Scenario | Type | Rule(s) |
|---|----------|------|---------|
| 1 | Adult customer books tickets successfully | Success | 1, 2, 3, 4 |
| 2 | Customer aged exactly 13 books the last remaining seats | Success (boundary) | 1, 3, 4 |
| 3 | Underage customer (12) cannot book tickets | Failure | 1 |
| 4 | Booking zero tickets is rejected | Failure | 2 |
| 5 | Booking a negative number of tickets is rejected | Failure | 2 |
| 6 | Customer cannot book more tickets than available seats | Failure | 3 |
| 7 | Sold-out movie cannot accept additional bookings | Failure | 5 |

7 scenarios: 2 successful, 5 failure. Every business rule is covered, including boundary
values (age exactly 13, booking exactly the remaining seats, 0 and negative quantities).
Each failure scenario also asserts the seat count is unchanged, so rule 4 is checked in
both directions.

Example (from `tests/acceptance/features/booking.feature`):

```gherkin
Scenario: Adult customer books tickets successfully
  Given a movie has 20 available seats
  And a customer is 25 years old
  When the customer books 2 tickets
  Then the booking is successful
  And 18 seats remain available

Scenario: Sold-out movie cannot accept additional bookings
  Given a movie has 10 available seats
  And the movie has been sold out
  And a customer is 25 years old
  When the customer books 1 ticket
  Then the booking is rejected with "Movie sold out"
  And 0 seats remain available
```

### 3.2 Implementation

- **Tool:** `pytest` + `pytest-bdd`. The scenarios are written in plain Gherkin in
  `booking.feature`; `scenarios("features/booking.feature")` turns every scenario into a
  pytest test automatically, so adding a scenario requires no new Python code if its steps
  already exist.
- **Step definitions** (`test_booking_acceptance.py`) use `parsers.parse` / `parsers.re`
  to pull values out of the English text (seat counts, ages, ticket counts, expected
  messages) and pass them to the driver. Steps are reusable across scenarios – 7 scenarios
  are built from only 6 step definitions.
- A fresh `BookingDriver` is created per scenario by a pytest fixture, so scenarios are
  independent.
- **Execution:** `python -m pytest -v` runs all acceptance and unit tests. All 9 tests pass.

> **Screenshot 5 – `python -m pytest -v` output with all tests passing**

### 3.3 Application Driver Layer

`drivers/booking_driver.py` sits between the test scenarios and the application:

- The **scenarios** state *what* the business wants ("a customer is 25 years old").
- The **step definitions** translate English into driver calls; they never import
  `Movie`, `Customer` or `BookingSystem`.
- The **driver** knows *how* the system works: which classes to build, how to call
  `book_ticket`, and how to read the result dictionary. It exposes business-level
  methods: `create_movie`, `create_customer`, `sell_out_movie`, `book_tickets`,
  `booking_succeeded`, `rejection_reason`, `available_seats`.

Benefits:

- **Separation of concerns / low coupling.** If `BookingSystem` changed to raise
  exceptions instead of returning a dict, or booking moved behind a REST API or the CLI,
  only the driver changes. The feature file and step definitions stay the same.
- **Readability.** Non-technical stakeholders can read and review the `.feature` file.
- **Reuse.** One driver method serves many scenarios, e.g. `sell_out_movie()` fills the
  movie *through the real booking path*, not by setting `available_seats = 0`, so the
  sold-out state is reached the same way a real user would reach it.

### 3.4 Architecture diagram

```
 +---------------------------------------------+
 |  booking.feature  (Given / When / Then)     |   business intent
 +----------------------+----------------------+
                        |  parsed by pytest-bdd
 +----------------------v----------------------+
 |  test_booking_acceptance.py (step defs)     |   English -> driver calls
 +----------------------+----------------------+
                        |  business-level API
 +----------------------v----------------------+
 |  drivers/booking_driver.py  (BookingDriver) |   Application Driver Layer
 +----------------------+----------------------+
                        |  implementation details
 +----------------------v----------------------+
 |  movie_booking package (src/)               |   system under test
 |   Movie   Customer   BookingSystem   cli    |
 +---------------------------------------------+
            ^ packaged by pyproject.toml -> dist/*.tar.gz, *.whl
```

## 4. Conclusion

The application is now a standards-based, installable Python package with a working
console command, verified in a clean environment from both the sdist and the wheel. The
business rules are captured as readable, executable Given/When/Then specifications. The
Application Driver keeps those specifications independent of the implementation, so they
stay valid as the system evolves.
