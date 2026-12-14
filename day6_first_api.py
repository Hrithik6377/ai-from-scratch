import requests

url="https://api.github.com/users/octocat"

response= requests.get(url, timeout=10)

print("status code:", response.status_code)

if response.status_code==200:
    data=response.json()
    print("username:", data["login"])
    print("name:", data["name"])
    print("public repos:", data["public_repos"])
    print("followers:", data["followers"])
    print("account create on:", data["created_at"])

else:
    print("request failed! could not fetch data.")
    