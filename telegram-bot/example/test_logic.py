"""Checks for logic.py -- no Telegram needed.

Run with:  uv run pytest      (or:  uv run test_logic.py)
"""

import os

import logic


def test_add_item():
    items = []
    assert logic.add_item(items, "  Milk ") == "Added 'milk'. Items on the list: 1."
    assert items == ["milk"]
    assert logic.add_item(items, "milk") == "'milk' is already on the list."
    assert items == ["milk"]


def test_add_nothing_is_an_error():
    try:
        logic.add_item([], "   ")
    except ValueError:
        return
    assert False, "add_item should raise ValueError"


def test_remove_item():
    items = ["milk", "tea", "bread"]
    assert logic.remove_item(items, "2") == "tea"
    assert items == ["milk", "bread"]
    for bad, error in (("abc", ValueError), ("0", IndexError), ("9", IndexError)):
        try:
            logic.remove_item(items, bad)
        except error:
            pass
        else:
            assert False, f"remove_item({bad!r}) should raise {error.__name__}"


def test_numbered():
    assert logic.numbered([]) == ""
    assert logic.numbered(["milk", "tea"]) == "1. milk\n2. tea\n"


def test_already_have():
    assert logic.already_have(["milk", "tea"], ["tea", "jam", "milk"]) == ["milk", "tea"]
    assert logic.already_have([], ["tea"]) == []


def test_count_by_letter():
    assert logic.count_by_letter(["milk", "meat", "tea"]) == {"m": 2, "t": 1}


def test_save_and_load():
    path = "test_items.txt"
    logic.save_items(path, ["milk", "green tea"])
    assert logic.load_items(path) == ["milk", "green tea"]
    os.remove(path)
    assert logic.load_items(path) == []  # no file -> empty list, no crash


if __name__ == "__main__":
    for name, test in list(globals().items()):
        if name.startswith("test_"):
            test()
            print("ok ", name)
