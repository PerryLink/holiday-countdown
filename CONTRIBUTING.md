# Contributing to holiday-countdown

## Project Status

holiday-countdown is a **personal project** maintained solely by [PerryLink](https://github.com/PerryLink). It is developed and updated in the author's spare time. External contributions are welcome, but please note that response times may vary.

## Reporting Issues

Found a bug or have a feature suggestion? Please [open an issue](https://github.com/PerryLink/holiday-countdown/issues) and include:

- A clear description of the problem or request
- Steps to reproduce (for bugs)
- Your Python version and operating system
- Expected behavior vs. actual behavior

## Development Setup

1. **Fork and clone the repository:**

   ```bash
   git clone https://github.com/PerryLink/holiday-countdown.git
   cd holiday-countdown
   ```

2. **Install Poetry** (if not already installed):

   ```bash
   pip install poetry
   ```

3. **Install project dependencies:**

   ```bash
   poetry install
   ```

4. **Run the test suite to verify your setup:**

   ```bash
   poetry run pytest -v
   ```

5. **Run the CLI locally:**

   ```bash
   poetry run holiday-countdown
   ```

## Code Standards

- Follow [PEP 8](https://peps.python.org/pep-0008/) for all Python code
- Keep functions small and focused on a single responsibility
- Write tests for any new functionality you add
- Maintain test coverage above 80%:

  ```bash
  poetry run pytest --cov=holiday_countdown --cov-fail-under=80
  ```

## Pull Request Process

1. Fork the repository and create a new branch from `main`:

   ```bash
   git checkout -b feature/your-feature-name
   ```

2. Make your changes with clear, descriptive commit messages

3. Ensure all tests pass:

   ```bash
   poetry run pytest
   ```

4. Check that coverage requirements are met:

   ```bash
   poetry run pytest --cov=holiday_countdown --cov-report=term-missing
   ```

5. Push your branch and open a pull request against `main` with a description of your changes

---

*This is a solo project. Contributions are appreciated, but review and merge timelines are not guaranteed.*

*Contact: novelnexusai@outlook.com*
