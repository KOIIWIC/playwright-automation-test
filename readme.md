# Playwright Automation Test

Automated E2E testing for SauceDemo website using Playwright and Page Object Model pattern.

## 🎯 Test Scenario
- Login to https://www.saucedemo.com/
- Add product to cart
- Complete checkout process
- Verify order confirmation

## 🛠️ Tech Stack
- Python 3.11+
- Playwright 1.40.0
- Pytest 7.4.3
- Page Object Model (POM)

## 📦 Installation

### 1. Clone repository
```bash
git clone <your-repo-url>
cd playwright-automation-test
```

### 2. Create virtual environment
```bash
python3 -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
playwright install chromium
```

## ▶️ Run Tests

### Headless mode (no browser UI)
```bash
pytest tests/test_checkout_flow.py -v
```

### Headed mode (see browser)
```bash
pytest tests/test_checkout_flow.py -v --headed
```

### Generate HTML report
```bash
pytest tests/test_checkout_flow.py --html=report.html
```

## 📁 Project Structure
```
playwright-automation-test/
├── pages/                  # Page Object Models
│   ├── base_page.py
│   ├── login_page.py
│   ├── inventory_page.py
│   ├── cart_page.py
│   └── checkout_page.py
├── tests/                  # Test cases
│   └── test_checkout_flow.py
├── requirements.txt
├── pytest.ini
└── README.md
```

## 🎓 Features
- ✅ Page Object Model design pattern
- ✅ No fixed waits (uses Playwright auto-wait)
- ✅ Clean and maintainable code
- ✅ Comprehensive assertions
- ✅ Ready for CI/CD integration

## 👤 Author
Kittaya Mahatthanadhamkul (Koi)