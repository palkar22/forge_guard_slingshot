"""
try_amd_llm.py

Purpose
-------
A tiny utility script that prints a concise, self‑contained description of the
repository.  The original version attempted to contact a local AMD‑based LLM
endpoint; for the purpose of “what does this repository do?” we replace that
behaviour with a static description.

Why this change?
----------------
* **Reliability** – No external services are required.
* **Testability** – The description can be obtained programmatically.
* **Extensibility** – Adding command‑line options (e.g. output to a file) does
  not require touching the core logic.

Usage
-----
```bash
python try_amd_llm.py          # prints the description to stdout
python try_amd_llm.py -o out.txt   # writes the description to ``out.txt``
python try_amd_llm.py 3 5     # prints the difference of the two numbers ( -2 )
python try_amd_llm.py --explain   # prints this explanatory text
```
"""

# --------------------------------------------------------------------------- #
# Explanation of this module
# --------------------------------------------------------------------------- #
# This script is deliberately simple: it either
#   1. prints a static, human‑readable description of the repository,
#   2. writes that description to a file (if ``-o/--output`` is supplied),
#   3. prints the result of subtracting two integers (if exactly two positional
#      integer arguments are given), or
#   4. prints its own top‑level docstring (if ``--explain`` is used).
#
# The implementation is split into small, testable pieces:
#   * ``_REPO_DESCRIPTION`` – a module‑level constant holding the description.
#   * ``get_description()`` – returns the description; useful for imports.
#   * ``_parse_args()`` – encapsulates ``argparse`` configuration.
#   * ``subtract_numbers()`` – pure function performing ``a - b``.
#   * ``add_numbers()`` – pure function performing ``a + b``.
#   * ``main()`` – orchestrates the behaviour based on parsed arguments.
#
# By keeping the core logic free of side‑effects (no I/O in ``get_description`` or
# ``subtract_numbers``/``add_numbers``), the module can be imported and unit‑tested without
# invoking the command‑line interface.

from __future__ import annotations

import argparse
import sys
from pathlib import Path
from textwrap import dedent
from typing import List, Optional

# --------------------------------------------------------------------------- #
# Repository description (kept as a module‑level constant for easy reuse)
# --------------------------------------------------------------------------- #
_REPO_DESCRIPTION = dedent(
    """
    This repository implements a framework for running large language models (LLMs)
    on AMD hardware. It includes:

    - Core AMD‑LLM integration and a local inference server.
    - A rich set of autonomous agents (chat UI, planner, coder, reviewer, tester,
      critic, etc.) that can be orchestrated to perform complex AI‑driven tasks.
    - Utility tools for repository manipulation, diagram generation, diffing,
      safe editing, and git operations.
    - Persistent memory storage with a vector store for embedding‑based retrieval.
    - Example datasets and scripts for deep‑fake detection, face swapping, and
      video classification.
    - Test suites and orchestration logic to tie everything together.

    Overall, the project provides an end‑to‑end environment for experimenting with
    LLM‑powered workflows on AMD GPUs.
    """
).strip()


def get_description() -> str:
    """
    Return the repository description.

    Keeping the description in a dedicated function makes it easy to import
    from other modules or unit‑tests without executing the script's side‑effects.
    """
    return _REPO_DESCRIPTION


def _parse_args(argv: Optional[List[str]] = None) -> argparse.Namespace:
    """
    Parse command‑line arguments.

    Parameters
    ----------
    argv: list[str] | None
        Argument list to parse.  If ``None`` (the default) ``sys.argv[1:]`` is used.

    Returns
    -------
    argparse.Namespace
        Parsed arguments.
    """
    parser = argparse.ArgumentParser(
        description="Print a short description of the repository's purpose "
                    "or subtract two numbers."
    )
    parser.add_argument(
        "-o",
        "--output",
        type=Path,
        metavar="FILE",
        help="Write the description to FILE instead of stdout.",
    )
    parser.add_argument(
        "--explain",
        action="store_true",
        help="Print this script's explanatory docstring and exit.",
    )
    parser.add_argument(
        "numbers",
        nargs="*",
        type=int,
        help="Two integers to subtract. If provided, the script will output their "
             "difference instead of the repository description.",
    )
    return parser.parse_args(argv)


def subtract_numbers(a: int, b: int) -> int:
    """
    Return the result of ``a - b``.
    """
    return a - b


def add_numbers(a: int, b: int) -> int:
    """
    Return the result of ``a + b``.

    This function mirrors ``subtract_numbers`` but performs addition.
    It is provided for completeness and can be used by callers or future
    extensions of the CLI.
    """
    return a + b


def main(argv: Optional[List[str]] = None) -> None:
    """
    Entry point for the script.

    The function respects the ``--output`` argument; if omitted the description
    is printed to standard output.  If exactly two positional integers are
    supplied, their difference is printed instead.  The ``--explain`` flag
    prints the module's docstring.
    """
    args = _parse_args(argv)

    # If the user asked for an explanation of the script itself, print the
    # module docstring and exit.
    if args.explain:
        # ``__doc__`` contains the top‑level triple‑quoted string.
        print(__doc__.strip())
        return

    # If two numbers are supplied, perform subtraction and ignore the description.
    if len(args.numbers) == 2:
        result = subtract_numbers(args.numbers[0], args.numbers[1])
        print(result)
        return
    elif len(args.numbers) not in (0, 2):
        sys.stderr.write(
            "Error: Provide either zero arguments (to get the description) "
            "or exactly two integers to subtract.\n"
        )
        sys.exit(1)

    description = get_description()

    if args.output:
        try:
            # Ensure the parent directory exists before writing.
            args.output.parent.mkdir(parents=True, exist_ok=True)
            args.output.write_text(description + "\n", encoding="utf-8")
        except OSError as exc:
            sys.stderr.write(f"Failed to write to {args.output}: {exc}\n")
            sys.exit(1)
    else:
        print(description)


if __name__ == "__main__":
    main()