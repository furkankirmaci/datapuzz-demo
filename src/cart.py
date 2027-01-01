def average_price(items):
    if not items:
        return 0
    return sum(items) / len(items)


def total(items):
    return sum(items)


def shipping(items):
    if total(items) >= 50:
        return 0
    if len(items) > 10:
        return 9
    return 5
