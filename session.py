from bs4 import BeautifulSoup
from seleniumwire import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from lists import chrome_args
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
import time
from dotenv import load_dotenv
import os

class XSesh:

    def __init__(self, user_agent, headers, port):

        # Proxy Service Credentials
        load_dotenv()
        USERNAME = os.getenv('PROXY_USERNAME')
        PASSWORD = os.getenv('PROXY_PASSWORD')
        ENDPOINT = f"isp.oxylabs.io:{port}"
        wire_options = {
            "proxy": {
                "http": f"http://{USERNAME}:{PASSWORD}@{ENDPOINT}",
                "https": f"https://{USERNAME}:{PASSWORD}@{ENDPOINT}",
            }
        }

        # Save cookies
        self.cookies = None

        # Set up Chrome options
        chrome_options = webdriver.ChromeOptions()
        chrome_options.add_argument(f'user-agent={user_agent}')
        
        # Add headers from the user agent configuration
        for header, value in headers.items():
            chrome_options.add_argument(f'--header={header}:{value}')
        
        # Add all arguments to chrome options to conserve data usage
        for arg in chrome_args:
            chrome_options.add_argument(arg)

        # Add the service to open window
        manage_driver = Service(ChromeDriverManager().install())

        # Load cookies if they exist
        if self.cookies:
            chrome_options.add_argument(f'--user-data-dir={self.cookies}')

        # Increase page load timeout
        self.driver = webdriver.Chrome(service=manage_driver, options=chrome_options, seleniumwire_options=wire_options)
        self.driver.set_page_load_timeout(60)

    def start_session(self, username, password):

        # If cookies are not loaded, log in
        if not self.cookies:

            # Load the login page
            self.driver.get("https://x.com/i/flow/login")
            time.sleep(10)

            # Username input field
            username_input = WebDriverWait(self.driver, 20).until(EC.presence_of_element_located((By.NAME, "text")))
            username_input.send_keys(username)
            time.sleep(10)

            # Click the next button
            next_button = WebDriverWait(self.driver, 20).until(EC.element_to_be_clickable((By.XPATH, "//span[text()='Next']/ancestor::button")))
            self.driver.execute_script("arguments[0].click();", next_button)
            time.sleep(10)

            # Password input field
            password_input = WebDriverWait(self.driver, 20).until(EC.presence_of_element_located((By.NAME, "password")))
            password_input.send_keys(password)
            time.sleep(10)

            # Hit enter to login
            password_input.send_keys(Keys.RETURN)
            time.sleep(30)

    def scrape_feed(self, x_url, x_username):

        # Go to desired account
        self.driver.get(x_url)
        time.sleep(10)

        # Parse HTML and extract readable text
        page_source = self.driver.page_source
        soup = BeautifulSoup(page_source, 'html.parser')
        readable_text = soup.get_text(separator='\n', strip=True)

        # Save results to txt file
        filepath = f'results/{x_username}.txt'
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(readable_text)

    def terminate_session(self):

        # Save cookies to instance variable
        self.cookies = self.driver.get_cookies()

        # Close session
        time.sleep(10)
        self.driver.quit()
