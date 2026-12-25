
import requests

url = "https://jsonplaceholder.typicode.com/posts"


def get_all_posts():
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    posts = response.json()
    return posts


def get_post_by_id(post_id):
    post_url = f"{url}/{post_id}"
    response = requests.get(post_url, timeout=10)
    response.raise_for_status()
    return response.json()


def search_posts(keyword):
    posts = get_all_posts()
    results = []

    for post in posts:
        if keyword.lower() in post["title"].lower():
            results.append(post)

    return results
