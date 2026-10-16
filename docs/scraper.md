# How Scraper.md Works:

## How it Works:

Is the core data extraction engine of the project, responsible for automatically connecting to real estate portals. Its purpose is to read the website's code to extract property titles and prices, saving them as structured data in a CSV file.

---

## Imports Used:

**Requests**: Connects to a URL and downloads the HTML cotent of a web page.
**BeautifulSoup**: Tool extraction that read HTML code, disorganized and allows data (title, price of the buildings, localitations) screening by tags
**Pandas**: Collects and organizes the extracted information into  a structured table with rows and columns, then exports the data directly to a CSV file.

---

## Files:

**agents.txt**: writing all the agents to get all data

**url.txt**: all the url's we want to extract information

---

## Methods:

**read_url**: How to open and read an file.txt in Python

---

**read_agents**: same problem has headers, list of web browsers , creating petitions that are been realized in normal computers.

---

**get_url** : We need to pass this parameter to this function -> url of the web page
    Also `session` because you need to give "cookies" to the next page you wanna read data.

*Problems*: We need to add "headers" because the web page detect us has a bot, because `import requests` of python say literally "I'm a python script". This web page has a basic security sistem that blocs this type of traffic instantly.

We need to add it to `requests.get`, if we get "200" on `response_status_code` NICE.

---

**extract_data**: We use here BeautifulSoup. From the html of the url, we need to extract the class were we can find the list of all apartments. For each apartment we get the price of it and clear all the "span"
if we can't "Price not visible".

We create a list of the parameters "Price", "Ubication" and "Oportunity".
Add rooms and meters

Now if we wont to be more precise, we need to add more parameters (bathrooms, garage? etc etc...)

---

**export_csv**: Create a csv file for excel , convert to DataFrame. In Data/Raw 