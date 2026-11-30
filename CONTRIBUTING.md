# Contributing to Rainfish

Thank you for your interest in Rainfish! Questions, bug reports, ideas and
code are all welcome.

## Getting help

If you're stuck, open a [GitHub issue](../../issues) and describe what you're
trying to do. It helps to include:

- what you did, step by step
- what you expected to happen, and what happened instead
- the text from Rainfish's "What is happening" log pane, if there is any
- your operating system, Python version (`python --version`) and, for steps
  6 and 7, your R version

## Reporting a bug

Please open an issue with the details above. If you can, attach a small
example (a frame or two, or the relevant CSV) that shows the problem. Don't
share data you aren't allowed to make public.

## Suggesting a feature

Open an issue describing the problem you'd like Rainfish to solve and how
you imagine it working. Support for new animals is especially welcome; you
can share an animal profile made with **Create your own...** (a `.json` file
in `files/profiles/`).

## Contributing code

1. Fork the repository and create a branch for your change.
2. Set up a development environment:

   ```bash
   python -m pip install -r requirements-dev.txt
   ```

3. Make your change. Keep to the existing style: plain, well-commented code,
   with messages and window text written for researchers rather than
   programmers.
4. Add or update tests in `tests/` for what you changed, and run them:

   ```bash
   python -m pytest
   ```

5. Open a pull request describing what you changed and why. The tests run
   automatically on Windows and Linux; please make sure they pass.

A few things to keep in mind:

- **Don't change the original R scripts' behavior by accident.** Rainfish
  writes configured copies of them into each project's `_generated` folder;
  if you need a new setting, add it to `write_configured_r()` in
  `rainfish_gui.py`, along with a test in `tests/test_r_config.py`.
- **Keep existing projects working.** Settings files and landmark files from
  older versions should still load.
- **`find_fish_and_landmarks.py` is kept unchanged** for the original
  killifish workflow; new landmarking features go in
  `find_animal_landmarks.py`.

## Code of conduct

Please be respectful and constructive in issues, discussions and pull
requests. Everyone is welcome here, whatever their background or level of
experience.
