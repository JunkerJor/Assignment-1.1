import pandas as pd
import sqlite3
from pathlib import Path


#Connects to the SQLite database and hands over all posts into a Pandas dataframe
# create a connection to the database
# load data from the database
# print the data, columns and the shape


def show_summary(db_name):
    with sqlite3.connect(db_name) as conn:
        query = "SELECT * FROM posts"
        df = pd.read_sql_query(query, conn)
        print(df.shape)
        print(df.columns)
        print(df.head(5))
        # return df

def posts_per_user(db_name):
    with sqlite3.connect(db_name) as conn:
        query = "SELECT * FROM posts"
        df = pd.read_sql_query(query, conn)
        print(df["userid"].value_counts())
        # return df


def filter_by_user(db_name, user_id):
    with sqlite3.connect(db_name) as conn:
        query = "SELECT * FROM posts"
        df = pd.read_sql_query(query, conn)
        df = df[df["userid"] == user_id]
        print(f"Posts from user {user_id}")
        return df