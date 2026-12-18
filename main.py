"""Вычислить результат арифметической операции над дробями."""

import argparse
from fractions import Fraction
from operator import add, mul, sub, truediv

OPERATIONS = {"add": add, "subtract": sub, "multiply": mul, "divide": truediv}


def parse_fraction(text: str) -> Fraction:
    try:
        return Fraction(text)
    except (ValueError, ZeroDivisionError) as exc:
        raise argparse.ArgumentTypeError("Введите число, например 3/8 или 0.25.") from exc


def main() -> None:
    parser = argparse.ArgumentParser(description="Калькулятор дробей")
    parser.add_argument("operation", choices=OPERATIONS)
    parser.add_argument("left", type=parse_fraction, metavar="ПЕРВАЯ_ДРОБЬ")
    parser.add_argument("right", type=parse_fraction, metavar="ВТОРАЯ_ДРОБЬ")
    args = parser.parse_args()

    try:
        result = OPERATIONS[args.operation](args.left, args.right)
    except ZeroDivisionError:
        parser.error("Делить на ноль нельзя.")
    print(result)


if __name__ == "__main__":
    main()
