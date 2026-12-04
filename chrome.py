import pandas as pd
import session
import time
import random
import json

class XCrawler:

    # Crawler is a constant (proxy, X acct) pair

    def __init__(self, port, username, password, user_agent, start_index):

        self.port = port
        self.credentials = {"username": username, "password": password}
        self.user_agent = user_agent
        self.current_index = start_index
        self.accounts_ls = pd.read_csv('accounts.csv')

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
