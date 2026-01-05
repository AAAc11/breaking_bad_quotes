import requests

def getting_quotes():
    url = 'https://api.breakingbadquotes.xyz/v1/quotes'
    response = requests.get(url)
    data = response.json()

    quote = data[0]["quote"]
    author = data[0]["author"]
    return quote, author
