# Movie Ticket Booking System

CSCN73010 – Software Quality III: Build and Release – Assignment 4.

A small Python application packaged as a distributable package (sdist + wheel)
and verified with automated Given/When/Then acceptance tests driven through an
Application Driver Layer.

## Project layout

```
pyproject.toml                  packaging configuration (PEP 621)
src/movie_booking/              the application package
    movie.py, customer.py, booking_system.py
    cli.py                      console entry point (movie-booking)
    __main__.py                 enables `python -m movie_booking`
drivers/booking_driver.py       Application Driver Layer
tests/unit/                     unit tests
tests/acceptance/features/      Gherkin .feature file (Given/When/Then)
tests/acceptance/test_booking_acceptance.py   pytest-bdd step definitions
```

## Business rules

1. Customers must be at least 13 years old to book tickets.
2. Ticket quantity must be greater than zero.
3. Customers cannot book more tickets than available seats.
4. Successful bookings reduce the available seat count.
5. Sold-out movies cannot accept additional bookings.

## Packaging commands (Windows PowerShell)

```powershell
# 1. Install the build tool
python -m pip install --upgrade build

# 2. Build the source distribution (.tar.gz) and wheel (.whl) into dist/
python -m build

# 3. Inspect the generated artifacts
dir dist
#   movie_booking_system-1.0.0.tar.gz
#   movie_booking_system-1.0.0-py3-none-any.whl

# 4. Create and activate a clean virtual environment
python -m venv clean-env
.\clean-env\Scripts\Activate.ps1
pip list            # only pip - proves the environment is clean

# 5. Install the wheel (or the .tar.gz) into the clean environment
pip install dist\movie_booking_system-1.0.0-py3-none-any.whl
# pip install dist\movie_booking_system-1.0.0.tar.gz   (alternative)

# 6. Run the installed application
movie-booking --version
movie-booking demo
movie-booking book --seats 20 --age 25 --tickets 2
python -m movie_booking demo

# 7. Leave the environment
deactivate
```

If `Activate.ps1` is blocked by execution policy, run
`Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass` first.

## Running the tests

```powershell
pip install pytest pytest-bdd
python -m pytest -v
```

`pyproject.toml` sets `pythonpath = ["src", "."]`, so the tests run from the
repository root without installing the package.
