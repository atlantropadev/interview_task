import pytest
from playwright.sync_api import expect

from interview_task.pages import InventoryPage

pytestmark = pytest.mark.ui


def test_inventory_lists_products(inventory_page: InventoryPage) -> None:
    expect(inventory_page.title).to_have_text("Products")
    expect(inventory_page.items).to_have_count(6)


def test_add_item_to_cart(inventory_page: InventoryPage) -> None:
    inventory_page.add_to_cart("Sauce Labs Backpack")
    expect(inventory_page.cart_badge).to_have_text("1")


def test_open_product_details(inventory_page: InventoryPage) -> None:
    page = inventory_page.page
    page.get_by_text("Sauce Labs Bolt T-Shirt").click()

    expect(page.locator("[data-test='back-to-products']")).to_be_visible()
    expect(page.locator("[data-test='inventory-item-name']")).to_have_text(
        "Sauce Labs Bolt T-Shirt"
    )
    expect(page.locator("[data-test='inventory-item-price']")).to_have_text("$15.99")


def test_sort_by_price_low_to_high(inventory_page: InventoryPage) -> None:
    inventory_page.sort_by("Price (low to high)")
    prices = inventory_page.prices()
    assert prices == sorted(prices)


@pytest.mark.parametrize("option", ["Name (A to Z)", "Name (Z to A)"])
@pytest.mark.parametrize("reverse", [False, True])
def test_sort_by_name(inventory_page: InventoryPage, option: str, reverse: bool) -> None:
    inventory_page.sort_by(option)
    names = inventory_page.names()
    assert names == sorted(names, reverse=reverse)
