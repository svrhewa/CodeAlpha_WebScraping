import requests
import pandas as pd
from bs4 import BeautifulSoup

# Website URL
base_url = "https://books.toscrape.com/catalogue/page-{}.html"

# Empty list to store book information
data = []

# Starting page
page = 1

print("Starting Web Scraping...\n")

# Scrape all pages
while True:

    url = base_url.format(page)

    response = requests.get(url)

    # Stop when no more pages are available
    if response.status_code != 200:
        break

    # Parse HTML content
    soup = BeautifulSoup(response.text, "html.parser")

    # Find all books
    books = soup.find_all("article", class_="product_pod")

    if not books:
        break

    # Extract book information
    for book in books:

        name = book.h3.a["title"]

        price = book.find(
            "p", class_="price_color"
        ).text

        availability = book.find(
            "p", class_="instock availability"
        ).text.strip()

        data.append({
            "Book Name": name,
            "Price": price,
            "Availability": availability
        })

    print(f"Page {page} scraped successfully!")

    page += 1


# Create DataFrame
df = pd.DataFrame(data)


# Clean price column and convert to numeric
df["Price"] = pd.to_numeric(
    df["Price"].str.replace(r"[^\d.]", "", regex=True),
    errors="coerce"
)


# Display dataset information
print("\n========== DATASET INFORMATION ==========")

df.info()


# Display first five records
print("\n========== FIRST FIVE BOOKS ==========")

print(df.head())


# Display price statistics
print("\n========== PRICE STATISTICS ==========")

print(df["Price"].describe())


# Count book availability
print("\n========== AVAILABILITY ==========")

print(df["Availability"].value_counts())


# Check missing values
print("\n========== MISSING VALUES ==========")

print(df.isnull().sum())


# Save dataset as CSV
df.to_csv("books_data.csv", index=False)



print("\n========== SCRAPING SUMMARY ==========")

print("Total books collected:", len(df))

print("Total pages scraped:", page - 1)

print("Dataset saved as: books_data.csv")

print("\nWeb Scraping Completed Successfully!")