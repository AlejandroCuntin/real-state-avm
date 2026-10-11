#import packages
import random
import time
import requests
from bs4 import BeautifulSoup
import pandas as pd 

def read_url():
    """Read and give it back the URL from url.txt"""

    urls = []

    with open("url.txt", "r") as file:
        for line in file:
            url = line.strip()
            if url:
                urls.append(url)

    return urls


def read_agents():
        #creating a User Agent list

    user_agent_list = [
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/137.0.0.0 Safari/537.36",
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:139.0) Gecko/20100101 Firefox/139.0",
        "Mozilla/5.0 (iPhone; CPU iPhone OS 18_5 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.5 Mobile/15E148 Safari/604.1",
    ]

    #generate a single random User Agent from the pool
    user_agent = random.choice(user_agent_list)

    #user the randomized User Agent
    headers = {"User-Agent": user_agent}

    return headers


def get_html(url):
    """Get the url of the web page"""
    
    try:
        with requests.get(url, headers=read_agents()) as response:
            response.raise_for_status() #give status of get
            status = response.status_code
        print(status)
    except:
        print("Error on URL")
        return None

    return response.text


def extract_data(html):
    """Get HTML, proccess it & extract the buildings"""
    #create a BeautifulSoup object, which represents the document as a nested data structure
    #parse the page

    soup = BeautifulSoup(html, 'html.parser')

    apartments = soup.find_all("div", class_='ad-preview')
    apartments_list = [] 

    for i in apartments:
        #we want the price of the apartments, if its an oportunity and where is located
        price = i.find("span", class_="ad-preview__price")
        oportunity = i.find(class_="ad-preview__product-top-tag--Exclusive")
        where = i.find(class_="ad-preview__title")


        if oportunity:
            clear_oportunity = oportunity.text.strip()
        else:
            clear_oportunity = "This apartment is not an oportunity"


        if price:
            clear_price = int(price.text.replace("€", "").replace(".", "").strip())
        else:
            clear_price= 0


        if where:
            clear_where=where.text.strip()
        else:
            clear_where="where"

        data_of_apartment = {
            "price": clear_price,
            "oportunity": clear_oportunity,
            "ubication": clear_where
        }

        apartments_list.append(data_of_apartment)

    return apartments_list

def export_csv(list_apartments):

    #convert the list to DataFrame of pandas
    df = pd.DataFrame(list_apartments)
    print(df)

    df.to_csv("./file.csv", sep=';', index=False, encoding='utf-8-sig')

def main():

    all_apartments = []  
    urls = read_url()

    for url in urls:
        html = get_html(url)
        if html:
            data_extracted = extract_data(html)
            all_apartments.extend(data_extracted)

        time.sleep(3)

    export_csv(all_apartments)

if __name__ == "__main__":
    main()

