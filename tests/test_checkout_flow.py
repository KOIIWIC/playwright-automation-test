"""
Test Cases สำหรับ E2E Checkout Flow
"""
import pytest
from playwright.sync_api import Page
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage


@pytest.fixture
def login_page(page: Page) -> LoginPage:
    return LoginPage(page)


@pytest.fixture
def inventory_page(page: Page) -> InventoryPage:
    return InventoryPage(page)


@pytest.fixture
def cart_page(page: Page) -> CartPage:
    return CartPage(page)


@pytest.fixture
def checkout_page(page: Page) -> CheckoutPage:
    return CheckoutPage(page)


def test_complete_checkout_flow(
    login_page: LoginPage,
    inventory_page: InventoryPage,
    cart_page: CartPage,
    checkout_page: CheckoutPage
):
    """Test complete checkout flow from login to order confirmation"""
    
    # Step 1: Login
    login_page.navigate()
    login_page.login("standard_user", "secret_sauce")
    assert "inventory.html" in login_page.page.url
    
    # Step 2: Add product to cart
    inventory_page.add_first_product_to_cart()
    cart_count = inventory_page.get_cart_count()
    assert cart_count == "1"
    
    # Step 3: Go to cart
    inventory_page.go_to_cart()
    assert "cart.html" in cart_page.page.url
    
    # Step 4: Verify cart
    item_count = cart_page.get_item_count()
    assert item_count == 1
    item_name = cart_page.get_first_item_name()
    assert len(item_name) > 0
    
    # Step 5: Proceed to checkout
    cart_page.proceed_to_checkout()
    assert "checkout-step-one.html" in checkout_page.page.url
    
    # Step 6: Fill information
    checkout_page.fill_checkout_information(
        first_name="John",
        last_name="Doe",
        postal_code="12345"
    )
    checkout_page.continue_checkout()
    
    # Step 7: Review order
    assert "checkout-step-two.html" in checkout_page.page.url
    total_price = checkout_page.get_total_price()
    assert "Total:" in total_price and "$" in total_price
    
    # Step 8: Finish checkout
    checkout_page.finish_checkout()
    
    # Step 9: Verify order complete
    assert "checkout-complete.html" in checkout_page.page.url
    confirmation_message = checkout_page.get_confirmation_message()
    assert "Thank you for your order" in confirmation_message
    assert checkout_page.is_order_complete()
