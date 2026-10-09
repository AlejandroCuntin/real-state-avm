#import packages
import csv
from numpy._core import shape_base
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


def extract_data(html):
    """Get HTML, proccess it & extract the buildings"""
    #create a BeautifulSoup object, which represents the document as a nested data structure
    #parse the page
    soup = BeautifulSoup(html, 'html.parser')
    apartments = soup.find_all("div", class_='ad-preview')

    apartments_list = [] 

    for i in apartments:
        #we want the price of the apartments
        price = i.find("span", class_="ad-preview__price")
        oportunity = i.find(class_="ad-preview__product-top-tag--Exclusive")
        where = i.find(class_="ad-preview__title")

        if oportunity:
            clear_oportunity = oportunity.text.strip()
        else:
            clear_oportunity = "This apartment is not an oportunity"

        if price:
            clear_price = price.text.strip()
        else:
            clear_price= "Price not visible"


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
    urls = read_url()
    for url in urls:
        html = get_html(url)
        data_extracted = extract_data(html)
        export_csv(data_extracted)

if __name__ == "__main__":
    main()

