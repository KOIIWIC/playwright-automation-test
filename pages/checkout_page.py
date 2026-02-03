"""
Checkout Page Object Model
จัดการหน้า Checkout ทั้ง 3 ขั้นตอน
"""
from pages.base_page import BasePage


class CheckoutPage(BasePage):
    """Page Object for Checkout Process (all steps)"""
    
    # Checkout Step 1: Your Information
    FIRST_NAME_INPUT = "#first-name"
    LAST_NAME_INPUT = "#last-name"
    POSTAL_CODE_INPUT = "#postal-code"
    CONTINUE_BUTTON = "#continue"
    CANCEL_BUTTON = "#cancel"
    ERROR_MESSAGE = "[data-test='error']"
    
    # Checkout Step 2: Overview
    SUBTOTAL = ".summary_subtotal_label"
    TAX = ".summary_tax_label"
    TOTAL = ".summary_total_label"
    FINISH_BUTTON = "#finish"
    
    # Checkout Complete
    COMPLETE_HEADER = ".complete-header"
    COMPLETE_TEXT = ".complete-text"
    
    def __init__(self, page):
        super().__init__(page)
    
    def fill_checkout_information(
        self, 
        first_name: str, 
        last_name: str, 
        postal_code: str
    ) -> None:
        """Fill checkout information"""
        self.fill(self.FIRST_NAME_INPUT, first_name)
        self.fill(self.LAST_NAME_INPUT, last_name)
        self.fill(self.POSTAL_CODE_INPUT, postal_code)
    
    def continue_checkout(self) -> None:
        """Continue to next step"""
        self.click(self.CONTINUE_BUTTON)
        self.wait_for_url("**/checkout-step-two.html")
    
    def get_error_message(self) -> str:
        """Get error message"""
        return self.get_text(self.ERROR_MESSAGE)
    
    def get_total_price(self) -> str:
        """Get total price"""
        return self.get_text(self.TOTAL)
    
    def get_subtotal_price(self) -> str:
        """Get subtotal price"""
        return self.get_text(self.SUBTOTAL)
    
    def finish_checkout(self) -> None:
        """Finish checkout"""
        self.click(self.FINISH_BUTTON)
        self.wait_for_url("**/checkout-complete.html")
    
    def get_confirmation_message(self) -> str:
        """Get order confirmation message"""
        return self.get_text(self.COMPLETE_HEADER)
    
    def is_order_complete(self) -> bool:
        """Check if order is complete"""
        return self.is_visible(self.COMPLETE_HEADER)
