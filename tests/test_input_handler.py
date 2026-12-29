import pytest

from utils.input_handler import get_menu_choice, get_item_index

# ---------- get_menu_choice tests ----------


def test_get_menu_choice(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: "2")

    result = get_menu_choice()

    assert result == "2"


def test_get_menu_choice_strips_whitespace(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: "  2  ")

    result = get_menu_choice()

    assert result == "2"


# ---------- get_item_index tests ----------


def test_get_item_index_valid_number(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: "2")

    result = get_item_index(3)

    assert result == 1


def test_get_item_index_first_item(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: "1")

    result = get_item_index(3)

    assert result == 0


def test_get_item_index_last_item(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: "3")

    result = get_item_index(3)

    assert result == 2


@pytest.mark.parametrize("choice", ["abc", "hello", "2.5", "-1"])
def test_get_item_index_invalid_input(monkeypatch, choice):
    monkeypatch.setattr("builtins.input", lambda _: choice)

    result = get_item_index(3)

    assert result == -1


@pytest.mark.parametrize("choice", ["0", "4", "10"])
def test_get_item_index_out_of_range(monkeypatch, choice):
    monkeypatch.setattr("builtins.input", lambda _: choice)

    result = get_item_index(3)

    assert result == -1


def test_get_item_index_empty_input(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: "")

    result = get_item_index(3)

    assert result == -1
