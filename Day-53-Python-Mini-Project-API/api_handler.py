import requests

url = "https://jsonplaceholder.typicode.com/posts"


def get_all_posts():
    response = requests.get(url, timeout = 10)
    response.raise_for_status()
    print("Status Code:", response.status_code)
    posts = response.json()
    return  posts

posts = get_all_posts()
print("Total Posts:", len(posts))
print("First Post:", posts[0])

def get_post_by_id(post_id):
    post_url = f"{url}/{post_id}"
    response = requests.get(post_url, timeout = 10)
    response.raise_for_status()
    print("Status Code:", response.status_code)
    return response.json()


post = get_post_by_id(5)
print("Post ID:", post["id"])
print("Title:", post["title"])
print("Body:", post["body"])


def search_posts(keyword):
    posts = get_all_posts()
    results = []
    for post in posts:
        if keyword.lower() in post["title"].lower():
            results.append(post)
    return results

results = search_posts("sunt")
print("Matching Posts:", len(results))
for post in results:
    print(post["id"], "-", post["title"] )