# Scraping X (formerly Twitter)

I became interested in web scraping as a way of collecting training data. Eventually, I decided to work on it as a standalone skill. I read online about the difficulty of scraping X since Elon purchased it, so I decided to try it out. The purpose of this was solely to develop the practice of web scraping, not to aggregate data from X. The repo consists of a multi-threaded web scraper designed to avoid detection while efficiently collecting recent posts from a given list of accounts.

## Disclaimer

**Educational and portfolio purposes only.** This project was built to demonstrate software engineering and data-collection skills. It is not a commercial product, and it is not intended for large-scale data collection, redistribution, or any use that violates a platform's rules.

**Not affiliated with X.** This project is independent. It is not affiliated with, endorsed by, or sponsored by X Corp. "X" and "Twitter" are trademarks of their respective owners.

**Terms of Service and robots.txt.** X's `robots.txt` disallows automated crawling for generic user agents, and X's Terms of Service restrict automated access and scraping. Running this tool may violate those terms and could result in account suspension, IP blocking, or other consequences. You are solely responsible for reviewing and complying with X's current Terms of Service, Developer Agreement, and robots.txt, and with all applicable laws.

**Use at your own risk.** This software is provided "as is," without warranty of any kind. The author is not liable for any damages, account actions, legal claims, or other consequences arising from its use or misuse.

**Privacy and data.** Do not use this tool to collect, store, or share other people's personal data without a lawful basis and any required consent. Respect the privacy and content rights of the account owners. Do not commit credentials, cookies, or tokens to this repository.

**Recommended alternative.** For any real-world use, use X's official API, which provides authorized access under defined rate limits and terms.

## Overview

The example provided in main.py begins with unique login credentials for two bots. It starts a thread for each, allowing us to scrape recent posts from two accounts simultaneously. Once they are logged in, the bot waits at specified times to mimic human behavior. A proxy service is used so a barebones version of the account page is opened to limit data usage. From there, recent posts are. saved to text files as shown below. In future iterations, they will be fed directly into a database.

![X Scraper Demo](./assets/demo.gif)

## Code

The code begins by importing necessary libraries:

- `BeautifulSoup4` for parsing HTML and extracting data
- `selenium-wire` for managing web requests with proxy support
- `selenium` components for browser automation and waiting conditions
- `webdriver_manager` to handle ChromeDriver installation
- `time` for adding delays
- `python-dotenv` for loading environment variables
- `os` for accessing environment variables

I also import a list of X accounts and chrome arguments. The chrome arguments allow us to open a more barebones version of the site since we're only concerned with text.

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

The `scrape_feed` function handles navigating to the given account, locating the most recent post, then saving it to a text file.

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
We have the `terminate_session` function to store cookies for the next session before closing the webdriver and ending the session.

```Python

def terminate_session(self):

    # Save cookies to instance variable
    self.cookies = self.driver.get_cookies()

    # Close session
    time.sleep(10)
    self.driver.quit()

```

The `XCrawler` class is created to represent each bot, which can conduct multiple sessions (`XSesh`).

The code begins by importing necessary libraries:

- `pandas` for reading the accounts.csv file
- `session` for using our `XSesh` class
- `time` for adding delays
- `random` for injecting randomness in delays
- `json` for setting user agents

A single bot consists of the port, login credentials, user agent, and starting index for the X account list.

```Python

class XCrawler:

    # Crawler is a constant (proxy, X acct) pair

    def __init__(self, port, username, password, user_agent, start_index):

        self.port = port
        self.credentials = {"username": username, "password": password}
        self.user_agent = user_agent
        self.current_index = start_index
        self.accounts_ls = pd.read_csv('accounts.csv')

```

The `send_crawler` function begins a session and scrapes the most recent posts from 200 X accounts, waiting with random delays between X accounts. The structure is set up so that someone could easily run the bot indefinitely given some small tweaks. You'd want to call `terminate_session` and start a new one ever so often to seem human.  In this way, you could keep the same `XCrawler` instance but have sessions begining and ending throughout. 

```Python

    def send_crawler(self):

        # Set user agent and headers
        with open('user.json', 'r') as f:
            user_data = json.loads(f.read())
            user_agent = user_data['user_agents'][self.user_agent]['user_agent']
            headers = user_data['user_agents'][self.user_agent]['headers']

        # Start session and log in to X if necessary
        x_sesh = session.XSesh(user_agent, headers, self.port)
        x_sesh.start_session(self.credentials['username'], self.credentials['password'])

        # Hold session open for 200 accounts
        for _ in range(200):
            
            # Set delay at 2 requests per minute on average with random variation for time interval
            delay = 30 + random.randint(-15, 15)
            time.sleep(delay)

            # Set next account
            x_url = self.accounts_ls['url'][self.current_index]
            x_username = self.accounts_ls['username'][self.current_index]

            # Scrape feed and save to txt file
            x_sesh.scrape_feed(x_url, x_username)

            # Increment account index (reset to 0 if index is at 999)
            self.current_index = (self.current_index + 1) % 1000
        
        # Save cookies and close session
        x_sesh.terminate_session()

        # long break at end of session - random length between 0.5 and 1.5 hours
        delay = 3600 + random.randint(-1800, 1800)
        time.sleep(delay)

```
