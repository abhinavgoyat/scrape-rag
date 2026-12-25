import json
from urllib.parse import urljoin
from playwright.sync_api import sync_playwright
URL = "https://quotes.toscrape.com/js/"
all_quotes=[]

def scrapper(URL):
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        
        page = browser.new_page()
        page.goto(URL)
        while True:
            page.wait_for_selector("div.quote")
        
            for quote in page.query_selector_all("div.quote"):
                text = quote.query_selector("span.text").inner_text()
                author = quote.query_selector("small.author").inner_text()
                all_quotes.append({
                            "question" : f"One of {author}'s quotes is:",
                            "answer" : text,
                            "source" : page.url
                        })
            
            next_link=page.query_selector("li.next a")
            if not next_link:
                break
            page.goto(urljoin(page.url, next_link.get_attribute("href")))
        
        browser.close()
            
if __name__=="__main__":
    scrapper(URL)
    with open("faqs.json",'w') as f:
        json.dump(all_quotes,f,indent=4)
    
    print("Success!")