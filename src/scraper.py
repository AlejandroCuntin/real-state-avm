#import packages

import requests
from bs4 import BeautifulSoup
import pandas as pd 

def read_url():
    """Read and give it back the URL from url.txt"""
    urls = []
    with open("../url.txt", "r") as file:
        for line in file:
            url = line.strip()
            if url:
                urls.append(url)
    return urls
def get_html(url):
    """Get the url of the web page"""

    headers = {
        "User-Agent": "Mozzila/5.0 (Windows NT) 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    }

    with requests.get(url, headers=headers) as response:
        response.raise_for_status() #give status of get
        status = response.status_code
    print(status)
    return response.text


def main():
    urls = read_url()
    for url in urls:
        html = get_html(url)
        print(url)

if __name__ == "__main__":
    main()