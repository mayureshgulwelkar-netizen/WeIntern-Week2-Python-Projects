
import requests
import csv
from bs4 import BeautifulSoup

# Website URL
URL =  "https://quotes.toscrape.com/"

def scrape_website(url):

    print("Connecting to website...")

    try:
        response = requests.get(
            url,
            headers={
                "User-Agent": "Mozilla/5.0 (compatible; EducationalScraper/1.0)"
            },
            timeout=15
        )

        response.raise_for_status()

        # Parse HTML
        soup = BeautifulSoup(response.text, "html.parser")

        # Extract page title
        title = soup.title.get_text(strip=True) if soup.title else "No title"

        print("\nWebsite Title:", title)

        data = []

        # Save title
        data.append({
            "website": url,
            "type": "Title",
            "text": title,
            "link": ""
        })

        # Extract headings
        for heading in soup.find_all(["h1", "h2", "h3"]):
            data.append({
                "website": url,
                "type": heading.name,
                "text": heading.get_text(" ", strip=True),
                "link": ""
            })

        # Extract links
        for link in soup.find_all("a", href=True):
            data.append({
                "website": url,
                "type": "Link",
                "text": link.get_text(" ", strip=True),
                "link": requests.compat.urljoin(url, link["href"])
            })

        # Save data to CSV
        with open(
            "scraped_data.csv",
            "w",
            newline="",
            encoding="utf-8"
        ) as file:

            fieldnames = [
                "website",
                "type",
                "text",
                "link"
            ]

            writer = csv.DictWriter(
                file,
                fieldnames=fieldnames
            )

            writer.writeheader()
            writer.writerows(data)

        print("\nScraping completed successfully!")
        print("Total records:", len(data))
        print("Output saved in scraped_data.csv")

    except requests.exceptions.RequestException as error:
        print("Website connection error:", error)

    except Exception as error:
        print("An error occurred:", error)


# Run program
if __name__ == "__main__":
    scrape_website(URL)
