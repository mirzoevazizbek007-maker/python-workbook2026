"""The brain of the shopping-list bot.

Only plain Python lives here: no Telegram, no internet. Every function takes
values and returns a value, so test_logic.py can check it without a bot.
"""

DATA_DIR = "data"


# ------------------------------------------------------------------ files --
def load_items(path):
    """Read the list from a file, one item per line. No file yet -> []."""
    try:
        with open(path, encoding="utf-8") as f:
            return [line.strip() for line in f if line.strip()]
    except FileNotFoundError:
        return []


def save_items(path, items):
    """Write the list to a file, one item per line."""
    with open(path, "w", encoding="utf-8") as f:
        for item in items:
            f.write(item + "\n")


# ------------------------------------------------------------------ lists --
def add_item(items, text):
    """Add an item to the list and return the reply for the user.

    Raises ValueError when there is nothing to add.
    """
    item = text.strip().lower()
    if item == "":
        raise ValueError("nothing to add")
    if item in items:
        return f"'{item}' is already on the list."
    items.append(item)
    return f"Added '{item}'. Items on the list: {len(items)}."


def remove_item(items, number_text):
    """Remove the item with this number (1, 2, 3, ...) and return it.

    Raises ValueError if number_text is not a whole number,
    and IndexError if there is no item with that number.
    """
    index = int(number_text) - 1
    if index < 0:
        raise IndexError("numbers start at 1")
    return items.pop(index)


# -------------------------------------------------------------- recursion --
def numbered(items, start=1):
    """'1. milk\\n2. tea\\n' -- written with recursion, no loop."""
    if not items:  # base case: nothing left to number
        return ""
    return f"{start}. {items[0]}\n" + numbered(items[1:], start + 1)


# -------------------------------------------------------------------- sets --
def already_have(items, wanted):
    """Which of the wanted things are already on the list? A sorted list."""
    return sorted(set(items) & set(wanted))


# ------------------------------------------------------------------- dicts --
def count_by_letter(items):
    """{'m': 2, 't': 1} -- how many items start with each letter."""
    counts = {}
    for item in items:
        first = item[0]
        counts[first] = counts.get(first, 0) + 1
    return counts
