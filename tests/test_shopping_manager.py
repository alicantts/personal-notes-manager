from managers.shopping_manager import (
    show_shopping_items,
    add_shopping_item,
    toggle_shopping_item,
    delete_shopping_item,
    clear_purchased_items,
)

from config import SHOPPING_STATUSES


def test_show_shopping_items(monkeypatch, tmp_path):
    from managers import shopping_manager

    captured = {}

    def fake_show_items(file_path, statuses, item_label):
        captured["file_path"] = file_path
        captured["statuses"] = statuses
        captured["item_label"] = item_label

    monkeypatch.setattr(shopping_manager, "show_items", fake_show_items)

    file_path = tmp_path / "shopping.txt"
    show_shopping_items(file_path)

    assert captured["file_path"] == file_path
    assert captured["statuses"] == SHOPPING_STATUSES
    assert captured["item_label"] == "shopping item"


def test_add_shopping_item(monkeypatch, tmp_path):
    from managers import shopping_manager

    captured = {}

    def fake_add_item(file_path, statuses, item_label):
        captured["file_path"] = file_path
        captured["statuses"] = statuses
        captured["item_label"] = item_label

    monkeypatch.setattr(shopping_manager, "add_item", fake_add_item)

    file_path = tmp_path / "shopping.txt"
    add_shopping_item(file_path)

    assert captured["file_path"] == file_path
    assert captured["statuses"] == SHOPPING_STATUSES
    assert captured["item_label"] == "shopping item"


def test_toggle_shopping_item(monkeypatch, tmp_path):
    from managers import shopping_manager

    captured = {}

    def fake_toggle_item(file_path, statuses, item_label):
        captured["file_path"] = file_path
        captured["statuses"] = statuses
        captured["item_label"] = item_label

    monkeypatch.setattr(
        shopping_manager,
        "toggle_item",
        fake_toggle_item,
    )

    file_path = tmp_path / "shopping.txt"
    toggle_shopping_item(file_path)

    assert captured["file_path"] == file_path
    assert captured["statuses"] == SHOPPING_STATUSES
    assert captured["item_label"] == "shopping item"


def test_delete_shopping_item(monkeypatch, tmp_path):
    from managers import shopping_manager

    captured = {}

    def fake_delete_item(file_path, statuses, item_label):
        captured["file_path"] = file_path
        captured["statuses"] = statuses
        captured["item_label"] = item_label

    monkeypatch.setattr(
        shopping_manager,
        "delete_item",
        fake_delete_item,
    )

    file_path = tmp_path / "shopping.txt"
    delete_shopping_item(file_path)

    assert captured["file_path"] == file_path
    assert captured["statuses"] == SHOPPING_STATUSES
    assert captured["item_label"] == "shopping item"


def test_clear_purchased_items(monkeypatch, tmp_path):
    from managers import shopping_manager

    captured = {}

    def fake_clear_completed_items(file_path, statuses, item_label):
        captured["file_path"] = file_path
        captured["statuses"] = statuses
        captured["item_label"] = item_label

    monkeypatch.setattr(
        shopping_manager,
        "clear_completed_items",
        fake_clear_completed_items,
    )

    file_path = tmp_path / "shopping.txt"
    clear_purchased_items(file_path)

    assert captured["file_path"] == file_path
    assert captured["statuses"] == SHOPPING_STATUSES
    assert captured["item_label"] == "shopping item"



def test_shopping_item_label_turkish(monkeypatch, tmp_path):
    from managers import shopping_manager
    from localization import set_language

    captured = {}

    def fake_show_items(file_path, statuses, item_label):
        captured["item_label"] = item_label

    monkeypatch.setattr(
        shopping_manager,
        "show_items",
        fake_show_items,
    )

    set_language("tr")

    try:
        show_shopping_items(tmp_path / "shopping.txt")
        assert captured["item_label"] == "alışveriş ürünü"
    finally:
        set_language("en")
