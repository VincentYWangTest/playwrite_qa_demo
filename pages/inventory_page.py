from playwright.sync_api import Page

class InventoryPage:
    def __init__(self, page: Page):
        self.page = page
        self.title = ".title"
        self.add_to_cart = ".btn_inventory"
        self.cart_icon = ".shopping_cart_link"

    def get_title(self):
        return self.page.inner_text(self.title)

    def add_first_item_to_cart(self):
        self.page.click(self.add_to_cart)