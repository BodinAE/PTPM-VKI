import sqlite3
import requests
from bs4 import BeautifulSoup
from .database import DatabaseRepository

class ForumParser:
    def fetch_page(self, url: str):
        page = requests.get(url).text
        return page

    def parse(self, page: str):
        soup = BeautifulSoup(page, 'html.parser')
        comments = []
        comments_html = soup.find_all("div", class_="answer_wrapper")
        for comment_html in comments_html:
            comment = {
                "id": int(comment_html.attrs["id"].split("_")[-1]),
                "name": comment_html.find("span", class_="user-summary__nickname").text.strip(),
                "message": comment_html.find("div", class_="answer__text").text.strip(),
            }
            comments.append(comment)
        return comments

    def parse_page(self, url: str):
        page = self.fetch_page(url)
        comments = self.parse(page)
        return comments

    def save_to_db(parsed_data, repository: DatabaseRepository):
        for comment in parsed_data:
            repository.add_comment(comment.get("id"), comment.get("name"), comment.get("message"))
