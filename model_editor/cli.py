"""Command-line model editor."""

import argparse


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="MsgFinder model editor")
    parser.add_argument("action", choices=("retrain", "finetune", "reset"))
    return parser


def main() -> int:
    args = build_parser().parse_args()
    print(f"Requested action: {args.action}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

