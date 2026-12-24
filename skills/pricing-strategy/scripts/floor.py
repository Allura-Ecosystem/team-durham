"""Calculate per-unit floors for charges on the same pretax sale price."""

import argparse
from decimal import Decimal, InvalidOperation
from fractions import Fraction


def floors(cost, charges, margin):
    """Return break-even and target floors as integer hundredths."""
    cost, charges, margin = (Fraction(x) for x in (cost, charges, margin))
    if min(cost, charges, margin) < 0 or charges + margin >= 1:
        raise ValueError("Use nonnegative inputs with charges + margin below 1.")

    def minimum(rate):
        amount = cost * 100 / (1 - rate)
        return -(-amount.numerator // amount.denominator)

    return minimum(charges), minimum(charges + margin)


def number(raw):
    try:
        value = Decimal(raw)
    except InvalidOperation:
        raise argparse.ArgumentTypeError("Expected a decimal number.") from None
    if not value.is_finite() or abs(value.as_tuple().exponent) > 100:
        raise argparse.ArgumentTypeError("Expected a finite decimal in range.")
    return value


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for key in ("cost", "charges", "margin"):
        parser.add_argument("--" + key, type=number, required=True)
    args = parser.parse_args()
    try:
        result = floors(args.cost, args.charges, args.margin)
    except ValueError as error:
        parser.error(str(error))
    for label, cents in zip(("Break-even", "Target floor"), result):
        print(f"{label}: {cents // 100}.{cents % 100:02d}")


if __name__ == "__main__":
    main()
