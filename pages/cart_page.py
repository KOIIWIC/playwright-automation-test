"""
Cart Page Object Model
จัดการหน้า Shopping Cart
"""
from pages.base_page import BasePage


class CartPage(BasePage):
    """Page Object for Shopping Cart Page"""
    
    # Locators
    CART_ITEMS = ".cart_item"
    CHECKOUT_BUTTON = "#checkout"
    CONTINUE_SHOPPING_BUTTON = "#continue-shopping"
    ITEM_NAME = ".inventory_item_name"
    
    def __init__(self, page):
        super().__init__(page)
    
    def is_cart_empty(self) -> bool:
        """Check if cart is empty"""
        return self.page.locator(self.CART_ITEMS).count() == 0
    
    def get_item_count(self) -> int:
        """Get number of items in cart"""
        return self.page.locator(self.CART_ITEMS).count()
    
    def get_first_item_name(self) -> str:
        """Get first item name"""
        return self.page.locator(self.ITEM_NAME).first.inner_text()
    
    def proceed_to_checkout(self) -> None:
        """Proceed to checkout"""
        self.click(self.CHECKOUT_BUTTON)
        self.wait_for_url("**/checkout-step-one.html")
