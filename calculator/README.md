# Calculator

A command-line calculator for whitespace-separated expressions using `+`, `-`, `*`, and `/`, with standard operator precedence. It prints successful results as JSON.

## Files

- `main.py` — command-line entry point; reads and evaluates an expression and reports results or errors.
- `tests.py` — unit tests for arithmetic, precedence, empty input, and invalid expressions.
- `lorem.txt` — miscellaneous text: “wait, this isn't lorem ipsum”.
- `pkg/calculator.py` — expression parsing and arithmetic implementation.
- `pkg/render.py` — formats expression and result as JSON.
- `pkg/morelorem.txt` — miscellaneous text: “lorem ipsum dolor sit amet”.
- `pkg/__pycache__/calculator.cpython-313.pyc`, `pkg/__pycache__/render.cpython-313.pyc` — generated Python bytecode cache files.

Run with `python main.py "3 + 5"`; run tests with `python tests.py`.

Stars whisper softly beneath the moonlit sky, dreams awaken with dawn.
