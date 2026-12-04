from dotenv import load_dotenv
import threading
import chrome
import os

# Crawlers
load_dotenv()
bot1 = chrome.XCrawler(os.getenv('scott_maxwell_port'), 
                       os.getenv('scott_maxwell_username'), 
                       os.getenv('scott_maxwell_password'), 
                       0,
                       3)

bot2 = chrome.XCrawler(os.getenv('dale_hodges_port'), 
                       os.getenv('dale_hodges_username'),
                       os.getenv('dale_hodges_password'), 
                       1, 
                       12)

# Create and start threads
thread1 = threading.Thread(target=bot1.send_crawler, args=())
thread2 = threading.Thread(target=bot2.send_crawler, args=())

# Start threads
thread1.start()
thread2.start()

# Wait for both threads to complete
thread1.join()
thread2.join()
