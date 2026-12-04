# X Web Scraping
A multi-threaded web scraper designed to avoid detection while efficiently collecting recent posts from a list of accounts on X (formerly Twitter).

## Overview
The example provided in main.py starts with unique login credentials for each user and starts a thread for each, allowing us to scrape their recent posts simultaneously. Once they are logged in, the bot waits at specified times to mimic human behavior and navigates to the given account page. From there, recent posts are saved to text files as shown below.

![X Scraper Demo](./assets/demo.gif)

## Features
- Selenium WebDriver to access X accounts with intelligent resource filtering to optimize network usage
- BeautifulSoup4 to extract posts from html
- OOP Principles
- Threading for concurrent execution on separate proxies
- Proxy management for avoiding detection
- JSON and CSV data handling

## Next Steps
- Create data pipeline using Kafka to establish real-time flow to database (instead of saving results to text files)
- Add a proper testing suite
- Tuning wait times at various steps
- Implement a message queue system for work distribution
- Implement retry mechanisms for failed requests



## Code 
The code begins by importing necessary libraries:

- `BeautifulSoup4` for parsing HTML and extracting data
- `selenium-wire` for managing web requests with proxy support
- `selenium` components for browser automation and waiting conditions
- `webdriver_manager` to handle ChromeDriver installation
- `time` for adding delays
- `python-dotenv` for loading environment variables
- `os` for accessing environment variables

I also import a list of X accounts and chrome arguments. I'll share those at the bottom of the page.

My first class is `XSesh` which handles each individual session. In this context, we'll say a session consists of opening a browser, scraping recent posts from our list of accounts for some number of hours, then closing the browser.

```python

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

```

The first function in our `XSesh` class is `start_session` which opens the browser and logs in to X unless it has stored cookies from the last session. 

```Python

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

```

```Python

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

```

```Python

def terminate_session(self):

    # Save cookies to instance variable
    self.cookies = self.driver.get_cookies()

    # Close session
    time.sleep(10)
    self.driver.quit()

```