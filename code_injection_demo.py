"""Intentionally vulnerable Python code-injection training example.

Never import this into the application or use it in production.
Run only in a disposable, isolated environment without sensitive data.
"""

import argparse


def execute_code(source):
    """Deliberately execute untrusted Python source for training."""
    exec(source)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--unsafe-demo",
        action="store_true",
        help="acknowledge that this demo executes arbitrary Python code",
    )
    args = parser.parse_args()
    if not args.unsafe_demo:
        parser.error("explicit opt-in is required: --unsafe-demo")

    print("WARNING: Input executes as Python with your current permissions.")
    source = input("Enter Python code (training only): ")
    execute_code(source)


if __name__ == "__main__":
    main()
