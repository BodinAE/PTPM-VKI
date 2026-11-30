from src import parser
from src import database

parser_ =  parser.ForumParser()
comments = parser_.parse_page('https://qna.habr.com/q/1413110')
db = database.DatabaseRepository('database.db')
for comment in comments:
    db.add_comment(comment["id"], comment["name"], comment["message"])