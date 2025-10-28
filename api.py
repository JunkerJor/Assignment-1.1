import requests
import json
import database


API_link = "https://jsonplaceholder.typicode.com/posts"

# function to catch errors to prevent the program from stopping
# If everything is alright this functions just fetches data from the API
def fetch_posts():
    try:
        response = requests.get(API_link)
        response.raise_for_status()        
        return response.json()
    except requests.ConnectionError:
        print("Could not connect to the API.")
    except json.JSONDecodeError:
        print("The server returned invalid JSON.")

# Saves new data in the API and catches errors, if the variable is no value an
# except block stops the program

def save_posts(db_name, posts):
    if posts:
        try:
            database.insert_posts(db_name, posts)
            print("data saved!")
        except Exception as e:
            print(f"Can not save data: {e}")