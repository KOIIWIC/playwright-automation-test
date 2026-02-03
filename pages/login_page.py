"""
Login Page Object Model
จัดการทุกอย่างที่เกี่ยวกับหน้า Login
"""
from pages.base_page import BasePage


class LoginPage(BasePage):
    """Page Object for SauceDemo Login Page"""
    
    # Locators
    USERNAME_INPUT = "#user-name"
    PASSWORD_INPUT = "#password"
    LOGIN_BUTTON = "#login-button"
    ERROR_MESSAGE = "[data-test='error']"
    
    def __init__(self, page):
        super().__init__(page)
        self.url = "https://www.saucedemo.com/"
    
    def navigate(self) -> None:
        """Navigate to login page"""
        self.navigate_to(self.url)
    
    def login(self, username: str, password: str) -> None:
        """
        Perform login
        
        Args:
            username: Username to login with
            password: Password to login with
        """
        self.fill(self.USERNAME_INPUT, username)
        self.fill(self.PASSWORD_INPUT, password)
        self.click(self.LOGIN_BUTTON)
        self.wait_for_url("**/inventory.html")
    
    def get_error_message(self) -> str:
        """Get error message text"""
        return self.get_text(self.ERROR_MESSAGE)

