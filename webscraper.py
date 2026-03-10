import requests
import sys
from bs4 import BeautifulSoup



try: 
    url = sys.argv[1]
except IndexError:
    print("Error: Please pass a url to scrape")
    exit()


article = requests.get(url)
soup = BeautifulSoup(article.content, "html.parser")

results = soup.find(id="ResultsContainer")

jobs = results.find_all("h2",string= lambda text: "python" in text.lower())

python_job_cards = [h2_element.parent.parent.parent for h2_element in jobs]
output = []
for job in python_job_cards:
    title = job.find("h2", class_ = "title").text
    company = job.find("h3", class_ = "company").text
    location = job.find("p", class_ = "location").text
    link = job.find_all("a")[1]["href"]

    output.append((title, company, location, link))

print(output)







