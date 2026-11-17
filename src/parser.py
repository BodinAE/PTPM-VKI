import sqlite3
import requests
from bs4 import BeautifulSoup
from database import DatabaseRepository

class ForumParser:
    def parse_page(url: str):
        page = requests.get(url).text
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

    def save_to_db(parsed_data, repository: DatabaseRepository):
        for comment in parsed_data:
            repository.add_comment(comment.get("id"), comment.get("name"), comment.get("message"))
