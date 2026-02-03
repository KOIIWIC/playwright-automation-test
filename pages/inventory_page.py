from pages.base_page import BasePage


class InventoryPage(BasePage):
    ADD_TO_CART_BUTTON = ".inventory_item:first-child .btn_inventory"
    CART_BADGE = ".shopping_cart_badge"
    CART_LINK = ".shopping_cart_link"
    
    def __init__(self, page):
        super().__init__(page)
    
    def add_first_product_to_cart(self) -> None:
        self.click(self.ADD_TO_CART_BUTTON)
        self.page.wait_for_selector(self.CART_BADGE, state="visible")
    
    def get_cart_count(self) -> str:
        return self.get_text(self.CART_BADGE)
    
    def go_to_cart(self) -> None:
        self.click(self.CART_LINK)
        self.wait_for_url("**/cart.html")