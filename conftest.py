# import pytest
# from selenium import webdriver
# from selenium.webdriver.chrome.service import Service as ChromeService
# from selenium.webdriver.firefox.service import Service as FirefoxService

# def pytest_addoption(parser):
#     parser.addoption('--browser_name', action='store', default="chrome",
#                      help="Choose browser: chrome or firefox")

# @pytest.fixture(scope="function")
# def browser(request):
#     browser_name = request.config.getoption("browser_name")
#     browser = None
    
#     if browser_name == "chrome":
#         print("\nstart chrome browser for test..")
#         # Укажите путь к chromedriver если нужно
#         browser = webdriver.Chrome()
#     elif browser_name == "firefox":
#         print("\nstart firefox browser for test..")
#         # Укажите путь к geckodriver если нужно
#         browser = webdriver.Firefox()
#     else:
#         raise pytest.UsageError("--browser_name should be chrome or firefox")
    
#     yield browser
#     print("\nquit browser..")
#     browser.quit()


import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

def pytest_addoption(parser):
    parser.addoption('--language', action='store', default='en',
                     help="Choose language: es, fr, en, etc.")

@pytest.fixture(scope="function")
def browser(request):
    language = request.config.getoption("language")
    
   
    options = Options()
    options.add_experimental_option('prefs', {'intl.accept_languages': language})
    
    print(f"\nstart chrome browser with {language} language..")
    browser = webdriver.Chrome(options=options)
    browser.implicitly_wait(5)
    
    yield browser
    
    print("\nquit browser..")
    browser.quit()