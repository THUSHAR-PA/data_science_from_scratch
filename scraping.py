from bs4 import BeautifulSoup
import requests 

url = ("https://raw.githubusercontent.com/joelgrus/data/master/getting-data.html")
html = requests.get(url).text 
soup = BeautifulSoup(html,'html5lib')
#scraping of text using html tags 


first_paragraph = soup.find('p')
print(first_paragraph)
first_paragraph_text = soup.p.text
print(first_paragraph_text)
first_paragraph_words = soup.p.text.split()
print(first_paragraph_words)

#Finding the attributes of tags 

first_paragraph_id = soup.p['id'] # raise key error if no id found 
print(first_paragraph_id)
first_paragraph_id2 = soup.p.get('id')#returns none if no id found 

# To get multiple tags at once 

all_paragraphs = soup.find_all('p')
print(all_paragraphs) # will return a list of content 
paragraphs_with_ids = [p for p in soup('p') if p.get('id')]
print(paragraphs_with_ids) # To return all paragraph wich has the attribute id 

# to find tags with specific class 

important = soup('p',{'class' : 'important'})
print(important)


#To get every span element inside a div element 

spans_inside_div = [span for div in soup('div') for span in div('span')]

print(spans_inside_div)