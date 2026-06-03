from playwright.sync_api import sync_playwright
from bs4 import BeautifulSoup
from urllib.parse import urljoin,urlparse
import numpy as np
import time
import pandas as pd

# This script scrapes the list of frogs on the FrogID website and stores the picture URLs in profilePics.csv
url = "https://www.frogid.net.au/frogs/"

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page()

    page.goto(url, wait_until="networkidle")

    html = page.content()
    soup = BeautifulSoup(html, "html.parser")

    container = soup.find("div", class_="frog-list__body")

    links = [
        urljoin(url, a["href"])
        for a in container.find_all("a", href=True)
    ]

    picData = pd.DataFrame({})


    for link in links:
        print(link)
        page.goto(link,wait_until="networkidle")
        html = page.content()
        soup = BeautifulSoup(html,"html.parser")
        container = soup.find("ul",class_="frog-photo-gallery__image-list sr-unmarked-list")
        if container:
            imageURLs = [urljoin(url, a["href"]) for a in container.find_all("a",href=True)]
            creditContainer = container.find_all("figcaption",class_="image-credit")
            credits = [i.get_text(strip=True) for i in creditContainer]
        else:
            imageURLs = []
            credits = []
        scientificName = soup.find("h1",class_="frog-detail-header__scientific-name").get_text(strip=True)
        print(scientificName,len(imageURLs),credits)
        N = len(imageURLs)
        imageURLs = np.pad(imageURLs,(0,8-len(imageURLs)),constant_values=None).tolist()
        credits = np.pad(credits,(0,8-len(credits)),constant_values=None).tolist()
        picData[scientificName] = [N] + imageURLs + credits

    picData.to_csv("profilePics.csv",index=False)


