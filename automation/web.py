import webbrowser
import urllib.parse
import time

from automation.apps import open_chrome_profile

# Selenium imports
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager


class WebController:
    def __init__(self):
        self.driver = None

    # 🔹 Lightweight functions

    def search_google(self, query):
        query = query.replace("search", "").strip()
        url = "https://www.google.com/search?q=" + urllib.parse.quote(query)
        webbrowser.open(url)

    def open_website(self, command):
        site = command.lower().replace("open", "").strip()

        if "." not in site:
            site += ".com"

        url = "https://" + site

        print(f"Opening {url}")
        webbrowser.open(url)

    def open_youtube(self, profile_key="mihir"):
        return open_chrome_profile(profile_key, "https://www.youtube.com")

    def play_youtube_search(self, query):
        search_url = f"https://www.youtube.com/results?search_query={query.replace(' ', '+')}"
        webbrowser.open(search_url)
        return f"Searching {query} on YouTube."

    # 🔥 Selenium Advanced Control

    def start_browser(self):
        if not self.driver:
            service = Service(ChromeDriverManager().install())
            self.driver = webdriver.Chrome(service=service)
            self.driver.maximize_window()

    def play_youtube_auto(self, query):
        self.start_browser()
        self.driver.get("https://www.youtube.com")
        time.sleep(3)

        search = self.driver.find_element(By.NAME, "search_query")
        search.clear()
        search.send_keys(query)
        search.send_keys(Keys.RETURN)

        time.sleep(5)

        videos = self.driver.find_elements(By.XPATH, '//a[@id="video-title"]')
        for video in videos:
            if video.is_displayed():
                video.click()
                break

    def close_browser(self):
        if self.driver:
            self.driver.quit()
            self.driver = None