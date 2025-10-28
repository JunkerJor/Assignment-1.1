# import database
from database import create_database, insert_posts
from api import *
from data_analysis import *

db_name = "posts.db"

def main():
    create_database(db_name)
    # data = fetch_posts()
    # save_posts(db_name, data)
    show_summary(db_name)
    posts_per_user(db_name)
    print(filter_by_user(db_name, 3))
    

if __name__== "__main__":
    main()

