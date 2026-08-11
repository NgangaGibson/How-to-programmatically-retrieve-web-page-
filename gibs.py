# Step 1: Import the installed libraries
import requests
from bs4 import BeautifulSoup

# Step 2: Fetch the page
url = 'https://quotes.toscrape.com/'
response = requests.get(url)

# Always check if the request was successful (status code 200)
if response.status_code == 200:
    # Step 3: Parse the data
    soup = BeautifulSoup(response.text, 'html.parser')
    
    # Step 4: Extract elements
    # Find all quote containers on the page
    quotes = soup.find_all('div', class_='quote')
    
    print(f"Found {len(quotes)} quotes:\n{'-'*40}")
    
    for quote in quotes:
        # Extract specific tags within each container
        text = quote.find('span', class_='text').text.strip()
        author = quote.find('small', class_='author').text.strip()
        
        # Step 5: Print the results
        print(f"\"{text}\"")
        print(f"— {author}\n")
else:
    print(f"Failed to fetch page. Status code: {response.status_code}")