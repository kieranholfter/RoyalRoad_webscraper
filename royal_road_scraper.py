import os
import requests
from bs4 import BeautifulSoup

FILE_NAME = "cache.html"
if not os.path.exists(FILE_NAME):
	print("Downloading page...")
	r = requests.get("https://www.royalroad.com/fictions/rising-stars")
	with open(FILE_NAME, "w", encoding = "utf-8") as f:
		f.write(r.text)

with open(FILE_NAME, "r", encoding="utf-8") as f:
	html = f.read()

soup = BeautifulSoup(html, "html.parser")
books = soup.find_all("div", class_="fiction-list-item row")

data_list = []

for book in books:
	title = "Unknown"
	tags_str = "None"
	total_views = "0"
	total_followers = "0"
	total_pages = "0"
	total_chapters = "0"
	date_published = "Unknown"
	synopsis_text = "No synopsis"   
	title = book.find("h2", class_="fiction-title").text.strip()
	tags = book.find("span", class_="tags")
	if tags:
		tag_list = [t.text.strip() for t in tags.find_all("a")]
		comma_separated_tags = "- ".join(tag_list)
	views_container = book.find("i", class_="fa-eye")
	if views_container:
		total_views = views_container.find_next("span").text.strip()
	synopsis = book.find("div", class_="margin-top-10 col-xs-12").text.strip()
	followers_eye = book.find("i", class_ = "fa-users")
	if followers_eye:
		total_followers = followers_eye.find_next("span").text.strip()
	pages_eye = book.find("i", class_="fa-book")
	if pages_eye:
		total_pages = pages_eye.find_next("span").text.strip()
	chapters_eye = book.find("i", class_="fa-list")
	if chapters_eye:
		total_chapters = chapters_eye.find_next("span").text.strip()
	date_eye = book.find("i", class_="fa-calendar")
	if date_eye:
		date_published = date_eye.find_next("span").text.strip()
	
	data_list.append([title, synopsis, comma_separated_tags, total_views, total_followers, total_pages, total_chapters, date_published])

import csv
with open("royal_road_data.csv", "w", newline="", encoding="utf-8") as f:
	writer = csv.writer(f)
	writer.writerow(['Title', 'Synopsis', 'Tags', 'Views', 'Followers', 'Pages', 'Chapters', 'Date Published'])
	writer.writerows(data_list)	
