from playwright.sync_api import Page, expect


"""
Base Page Object Model
ทุก page จะ inherit class นี้เพื่อใช้ function พื้นฐานร่วมกัน
"""
from playwright.sync_api import Page, expect


class BasePage:
    """Base class for all page objects"""
    
    def __init__(self, page: Page):
        self.page = page
    
    def navigate_to(self, url: str) -> None:
        """Navigate to a URL"""
        self.page.goto(url)
    
    def click(self, selector: str) -> None:
        """Click on an element"""
        self.page.click(selector)
    
    def fill(self, selector: str, text: str) -> None:
        """Fill in a text field"""
        self.page.fill(selector, text)
    
    def get_text(self, selector: str) -> str:
        """Get text from an element"""
        return self.page.locator(selector).inner_text()
    
    def is_visible(self, selector: str) -> bool:
        """Check if element is visible"""
        return self.page.locator(selector).is_visible()
    
    def wait_for_url(self, url_pattern: str) -> None:
        """Wait for URL to match pattern"""
        self.page.wait_for_url(url_pattern)
    
    def __init__(self, page: Page):
        self.page = page
    
    def navigate_to(self, url: str) -> None:
        self.page.goto(url)
    
    def click(self, selector: str) -> None:
        self.page.click(selector)
    
    def fill(self, selector: str, text: str) -> None:
        self.page.fill(selector, text)
    
    def get_text(self, selector: str) -> str:
        return self.page.locator(selector).inner_text()
    
    def is_visible(self, selector: str) -> bool:
        return self.page.locator(selector).is_visible()
    
    def wait_for_url(self, url_pattern: str) -> None:
        self.page.wait_for_url(url_pattern)
