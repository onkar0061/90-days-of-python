from api_handler import get_all_posts
from api_handler import search_posts
from api_handler import get_post_by_id
import requests

def handle_api_error(error):
    if isinstance(error,requests.exceptions.Timeout):
        print("API request took too long.")

    elif isinstance(error, requests.exceptions.ConnectionError):
        print("Unable to connect to the server.")

    elif isinstance(error, requests.exceptions.HTTPError):
        print("HTTP request failed. Please check the requested resource.")

    elif isinstance(error, requests.exceptions.RequestException):
        print("An unexpected API request error occurred.")
    



def show_menu():

    print(""" =================================
    PUBLIC API EXPLORER
=================================

1. View All Posts
2. Search Post by ID
3. Search Posts by Title
4. View Total Posts
5. Exit""")
    


while True:
    show_menu()
    choice = input("Enter Your Choice: ")
    if choice == "5":
        print("Thank you for using Public API Explorer!")
        break
    elif  choice == "1":
        try:
            posts = get_all_posts()
            for post in posts:
                print(post["id"], "-", post["title"])
        except requests.exceptions.RequestException as error:
            handle_api_error(error)
        
    elif choice == "2":
        try:
            post_id = int(input("Enter Post ID: "))
            if 1<= post_id <=100:
                post = get_post_by_id(post_id)
                print("Post ID:", post["id"])
                print("Title:", post["title"])
                print("Body:", post["body"])
            else:
                print("Post ID must be between 1 and 100.")
        except ValueError:
            print("Invalid input! Please enter a numeric Post ID.")
        except requests.exceptions.RequestException as error:
            handle_api_error(error)

    elif choice == "3":
        try:
            keyword = input("Enter Title Keyword: ").strip()
            if not keyword:
                print("Invalid Input! Please enter a title keyword.")

            else:
                results  = search_posts(keyword)
                if results:
                    for post in results:
                        print("Post  ID:", post["id"])
                        print("Post Title:", post["title"])
                else:
                    print("No Posts Found!")
            
        except requests.exceptions.RequestException as error:
            handle_api_error(error)

            
    elif  choice == "4":
        try:
            posts = get_all_posts()
            print("Total Posts:",len(posts))
        except requests.exceptions.RequestException as error:
            handle_api_error(error)
    
    else:
        print("Please Select Correct Option!")