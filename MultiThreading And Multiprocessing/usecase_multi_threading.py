import requests
from bs4 import BeautifulSoup
import time
from concurrent.futures import ThreadPoolExecutor

def fetch_content(url):
    response = requests.get(url)
    soup = BeautifulSoup(response.content, "html.parser")
    print(f"Fetched {len(soup.text)} characters from {url}")

if __name__ == "__main__":
    urls = [
        "https://python.langchain.com/v0.2/docs/tutorials/",
        "https://python.langchain.com/v0.2/docs/introduction/",
        "https://python.langchain.com/v0.2/docs/concepts/"
    ]

    start_time = time.time()

    with ThreadPoolExecutor(max_workers=3) as executor:
        executor.map(fetch_content, urls)

    print("All web pages fetched")
    print("Time taken:", time.time() - start_time)