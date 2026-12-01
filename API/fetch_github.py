import urllib.request
import json

url = "https://api.github.com/users/gurnoorkaur-sudo"
req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})

with urllib.request.urlopen(req) as response:
    data = json.loads(response.read().decode())

with open("github_response.json", "w") as f:
    json.dump(data, f, indent=4)

print("API Status: Success")
print("GitHub Username:", data.get("login"))
print("Public Repositories:", data.get("public_repos"))
