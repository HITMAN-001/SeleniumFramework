# Selenium Automation Framework for CandyMapper

> **Comprehensive Selenium framework demonstrating ALL concepts from the interview preparation guide**

## 🎯 Overview

This is a production-ready Selenium automation framework built using **Page Object Model (POM)** design pattern. It demonstrates every Selenium concept covered in the interview preparation guide through automated tests on [candymapper.com](https://candymapper.com/).

## ✨ Features

- ✅ **Page Object Model** architecture
- ✅ **ALL Selenium concepts** demonstrated
- ✅ **3 comprehensive test scripts** covering different aspects
- ✅ **Pytest framework** with fixtures and markers
- ✅ **Automatic screenshot** on test failure
- ✅ **Structured logging** with file and console output
- ✅ **Configuration management** via JSON
- ✅ **Cross-browser support** (Chrome, Firefox)
- ✅ **Headless mode** support
- ✅ **HTML test reports**

## 📁 Project Structure

```
selenium_framework/
├── config/
│   └── config.json                 # Configuration settings
├── pages/
│   ├── base_page.py               # Base page with 50+ common methods
│   ├── home_page.py               # Home page object
│   ├── contact_page.py            # Contact form page object
│   └── downloads_page.py          # Downloads page object
├── tests/
│   ├── conftest.py                # Pytest fixtures
│   ├── test_comprehensive.py     # Main test covering ALL concepts
│   ├── test_navigation.py        # Navigation tests
│   └── test_interactions.py      # Interaction tests
├── utils/
│   ├── driver_factory.py         # WebDriver factory
│   ├── logger.py                 # Logging utility
│   └── helpers.py                # Helper functions
├── data/
│   └── test_data.json            # Test data
├── reports/                       # Test reports (generated)
├── screenshots/                   # Screenshots (generated)
├── downloads/                     # Downloaded files (generated)
├── logs/                         # Log files (generated)
├── requirements.txt              # Dependencies
└── pytest.ini                    # Pytest configuration
```

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

### Installation

1. **Navigate to the framework directory:**
   ```bash
   cd "E:\Personal Project\Tennis Club\selenium_framework"
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

### Running Tests

**Run all tests:**
```bash
pytest tests/ -v
```

**Run specific test file:**
```bash
pytest tests/test_comprehensive.py -v
```

**Run with HTML report:**
```bash
pytest tests/ -v --html=reports/report.html --self-contained-html
```

**Run specific test markers:**
```bash
pytest -m comprehensive -v
pytest -m navigation -v
pytest -m interaction -v
```

**Run in headless mode:**
Edit `config/config.json` and set `"headless": true`, then run tests normally.

## 📚 Selenium Concepts Covered

### ✅ Locator Strategies (All 8)
- ID, NAME, CLASS_NAME, TAG_NAME
- LINK_TEXT, PARTIAL_LINK_TEXT
- CSS_SELECTOR, XPATH

### ✅ XPath (Complete Coverage)
- **All 13 axes**: child, parent, ancestor, descendant, following, preceding, following-sibling, preceding-sibling, self, ancestor-or-self, descendant-or-self, attribute, namespace
- **Functions**: contains(), starts-with(), normalize-space(), text(), position(), last(), count(), concat(), substring()

### ✅ CSS Selectors
- Attribute selectors (`[type='text']`, `[href^='https']`, `[href*='login']`, `[href$='.pdf']`)
- Pseudo-classes (`:first-child`, `:last-child`, `:nth-child()`)
- Combinators (`>`, ` `, `+`, `~`)

### ✅ Waits & Synchronization
- Explicit waits (WebDriverWait)
- Expected conditions (all major ones)
- Fluent wait
- Custom wait conditions

### ✅ Advanced Interactions
- **JavaScript Executor**: scroll, click, attribute manipulation, property access
- **Actions Class**: hover, double-click, right-click, drag-and-drop, keyboard shortcuts
- **Keyboard Actions**: CTRL+A, CTRL+C, TAB, ENTER, ESC, arrow keys

### ✅ Complex Scenarios
- Alert handling (accept, dismiss, get text, send keys)
- Frame/iFrame switching
- Multiple window/tab handling
- File downloads with verification
- Cookie management (add, get, delete)
- Screenshot capture (full page and element)
- Stale element handling

### ✅ Framework Design
- Page Object Model
- Base page pattern
- Driver factory
- Configuration management
- Logging
- Pytest fixtures
- Screenshot on failure
- HTML reporting

## 📖 Test Scripts

### 1. test_comprehensive.py
**The main comprehensive test** covering ALL Selenium concepts in a single test flow:
- All 8 locator strategies
- All 13 XPath axes
- XPath functions
- CSS selectors
- Explicit waits with expected conditions
- JavaScript executor
- Actions class
- Element state verification
- iFrame handling
- Form interactions
- Browser navigation
- File downloads
- Screenshots
- Multiple windows
- Cookie management

**Run:** `pytest tests/test_comprehensive.py -v -s`

### 2. test_navigation.py
Navigation-focused tests:
- Page navigation
- Browser history (back, forward, refresh)
- URL verification
- Link testing
- Page title verification

**Run:** `pytest tests/test_navigation.py -v`

### 3. test_interactions.py
Interaction-focused tests:
- Hover interactions
- Keyboard shortcuts
- Double-click and right-click
- Scroll operations
- Element highlighting
- Chained actions

**Run:** `pytest tests/test_interactions.py -v`

## ⚙️ Configuration

Edit `config/config.json` to customize:

```json
{
  "base_url": "https://candymapper.com/",
  "browser": "chrome",           // or "firefox"
  "headless": false,             // true for headless mode
  "explicit_wait": 10,           // default wait timeout
  "screenshot_on_failure": true,
  "window_size": {
    "width": 1920,
    "height": 1080
  }
}
```

## 📊 Reports

After running tests, view the HTML report:
```bash
start reports/report.html
```

## 📸 Screenshots

Screenshots are automatically captured:
- On test failure (in `screenshots/` folder)
- Manually in tests (using `page.take_screenshot()`)

## 📝 Logs

Detailed logs are saved in `logs/` folder with timestamps.

## 🎓 Interview Preparation

This framework is designed to demonstrate expertise in:
- **Selenium WebDriver** - All core concepts
- **Python** - Object-oriented programming, fixtures, decorators
- **Test Automation** - Framework design, best practices
- **Page Object Model** - Industry-standard design pattern
- **Pytest** - Modern Python testing framework

## 🔧 Troubleshooting

**Issue: ChromeDriver not found**
- Solution: The framework uses `webdriver-manager` which automatically downloads drivers

**Issue: Tests fail with timeout**
- Solution: Increase `explicit_wait` in `config/config.json`

**Issue: Download tests fail**
- Solution: Check `downloads/` folder permissions

**Issue: Screenshots not captured**
- Solution: Ensure `screenshots/` folder exists and has write permissions

## 📚 Additional Resources

- [Selenium Documentation](https://www.selenium.dev/documentation/)
- [Pytest Documentation](https://docs.pytest.org/)
- [Page Object Model Pattern](https://www.selenium.dev/documentation/test_practices/encouraged/page_object_models/)

## 🤝 Contributing

This is an interview preparation framework. Feel free to:
- Add more page objects
- Add more test scenarios
- Enhance existing tests
- Improve documentation

## 📄 License

This project is for educational and interview preparation purposes.

---

**Created for comprehensive Selenium interview preparation** 🚀
