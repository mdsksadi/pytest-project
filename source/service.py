import requests

database={
    1: "Alice",
    2: "Bob",
    3: "Charlie"
}

def get_user_from_database(user_id):
    return database.get(user_id)

# The get_users_from_api function is designed to fetch user data from an external API. It sends a GET request to the specified URL and checks the response status code. If the request is successful (status code 200), it returns the JSON data from the response. If the request fails, it raises an HTTPError, indicating that no data could be retrieved.
def get_users_from_api():
    response = requests.get("https://jsonplaceholder.typicode.com/users")
    if response.status_code == 200:
        return response.json()
    else:
        raise requests.HTTPError("Failed to fetch users from API")