"""Пример приветствия с аргументом командной строки."""

import argparse


def greet(name: str) -> str:
    return f"Привет, {name}!"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("name", nargs="?", default="мир")
    args = parser.parse_args()
    print(greet(args.name))


if __name__ == "__main__":
    main()
