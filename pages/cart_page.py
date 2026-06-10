from playwright.sync_api import Page

class CartPage:
    def __init__(self, page: Page):
        self.page = page
        self.cart_item = ".cart_item"

    def get_item_count(self):
        return self.page.locator(self.cart_item).count()