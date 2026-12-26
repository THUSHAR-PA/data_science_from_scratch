import requests, json
from collections import Counter 
from dateutil.parser import parse 

created_at = "2026-10-03"
github_user = "THUSHAR-PA"

endpoints = f"https://api.github.com/users/{github_user}/repos"

repos = json.loads(requests.get(endpoints).text)

#print(repos)

dates = [parse(repo["created_at"]) for repo in repos]

last_5_repositories = sorted(repos, key = lambda r:r["pushed_at"], reverse = True)[:5]

print(last_5_repositories[:5])

last_5_languages = [repo["language"] for repo in last_5_repositories]
print(last_5_languages)