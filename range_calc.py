"""Велоток • https://welotok.ru/raschety/ — расчёт сценариев, без телеметрии."""

import json
import math
import re
import sys


# Имя аргумента, нижняя и верхняя границы включительно.
FIELDS = {
    "range": [("V", 1, 150), ("Ah", 0.1, 500), ("Wh_km", 1, 200), ("reserve_pct", 0, 95)],
    "charge": [
        ("V", 1, 200), ("Ah", 0.1, 500), ("start_pct", 0, 100), ("end_pct", 0, 100),
        ("loss_pct", 0, 95), ("rub_kwh", 0, 10000), ("cycles", 0, 500),
    ],
    "own": [
        ("purchase", 1, 10000000), ("sale", 0, 10000000), ("months", 1, 600),
        ("km_month", 0, 100000), ("power", 0, 1000000), ("service", 0, 1000000),
        ("other", 0, 1000000),
    ],
    "cold": [
        ("summer_km", 0.1, 2000), ("trip_km", 0, 5000), ("mild_pct", 0, 100),
        ("hard_pct", 0, 100), ("reserve_pct", 0, 100),
    ],
}


def calculate(mode, *values):
    """Возвращает словарь без промежуточного округления. См. calculations.md."""
    if mode not in FIELDS or len(values) != len(FIELDS[mode]):
        raise ValueError("Проверьте режим и число параметров (--help)")
    for (name, lo, hi), value in zip(FIELDS[mode], values):
        if type(value) not in (int, float) or not lo <= value <= hi:
            raise ValueError(f"{name} вне диапазона {lo}…{hi}")
        if name in ("months", "cycles") and value != int(value):
            raise ValueError(f"{name} должно быть целым")

    if mode == "range":
        v, ah, use, reserve = values
        energy = v * ah
        budget = energy * (1 - reserve / 100)
        return dict(nominal_wh=energy, trip_wh=budget, range_km=budget / use)
    if mode == "charge":
        v, ah, start, end, loss, tariff, cycles = values
        if end <= start:
            raise ValueError("Конечный заряд должен быть выше начального")
        battery = v * ah * (end - start) / 100000
        wall = battery / (1 - loss / 100)
        return dict(battery_kwh=battery, wall_kwh=wall, charge_rub=wall * tariff,
                    month_kwh=wall * cycles, month_rub=wall * tariff * cycles)
    if mode == "own":
        price, sale, months, km, power, service, other = values
        if sale > price:
            raise ValueError("Цена продажи превышает цену покупки")
        depreciation = (price - sale) / months
        monthly = power + service + other + depreciation
        return dict(depreciation_rub_month=depreciation, month_rub=monthly,
                    term_rub=monthly * months, rub_km=monthly / km if km else None)

    summer, trip, mild, hard, reserve = values
    if mild > hard:
        raise ValueError("Задайте снижение пробега от меньшего к большему")
    budget = summer * (1 - reserve / 100)
    low, high = budget * (1 - hard / 100), budget * (1 - mild / 100)
    return dict(low_km=low, high_km=high, margin_low_km=low - trip, margin_high_km=high - trip)


def self_test():
    cases = [
        ("range", [60, 30, 25, 20], "range_km", 57.6),
        ("range", [48, 20.5, 25, 0], "nominal_wh", 984),
        ("charge", [48, 20, 20, 80, 20, 8, 20], "month_rub", 115.2),
        ("charge", [48, 20, 0, 100, 0, 8, 0], "wall_kwh", 0.96),
        ("own", [90000, 36000, 36, 450, 160, 950, 390], "month_rub", 3000),
        ("own", [100, 100, 1, 0, 0, 0, 0], "rub_km", None),
        ("cold", [60, 35, 15, 35, 20], "margin_low_km", -3.8),
    ]
    for mode, args, key, expected in cases:
        actual = calculate(mode, *args)[key]
        if not (actual is None if expected is None else math.isclose(actual, expected)):
            raise AssertionError((mode, key, actual, expected))
    invalid = [
        ("range", 60, 30, 0, 20), ("range", 60, math.nan, 25, 20),
        ("charge", 48, 20, 90, 80, 20, 8, 20), ("charge", 48, 20, 0, 90, 100, 8, 20),
        ("own", 100, 101, 2, 0, 0, 0, 0), ("own", 100, 90, 1.5, 0, 0, 0, 0),
        ("cold", 60, 35, 35, 15, 20), ("range", 60),
    ]
    for args in invalid:
        try:
            calculate(*args)
        except ValueError:
            continue
        raise AssertionError(args)
    print(f"OK ({len(cases) + len(invalid)})")


if __name__ == "__main__":
    args = sys.argv[1:]
    if not args or args == ["--help"]:
        for mode, fields in FIELDS.items():
            print(mode, *(field[0] for field in fields))
        print("--test")
    elif args == ["--test"]:
        self_test()
    else:
        try:
            if any(not re.fullmatch(r"[0-9]+(?:[.,][0-9]+)?", v) for v in args[1:]):
                raise ValueError("Ожидаются неотрицательные десятичные числа")
            data = calculate(args[0], *(float(v.replace(",", ".")) for v in args[1:]))
            print(json.dumps({k: round(v, 10) if v is not None else None for k, v in data.items()}))
        except ValueError as exc:
            print(exc, file=sys.stderr)
            sys.exit(2)
