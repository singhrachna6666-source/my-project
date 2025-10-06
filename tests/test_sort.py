from pages.inventory_page import InventoryPage

def test_sort_z_to_a(login):
    inv = InventoryPage(login)
    inv.sort_z_to_a()
    names = inv.get_items()
    assert names == sorted(names,reverse=True)