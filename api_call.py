import json
import urllib.request

url = "https://api.github.com/users/heyurong1987-boop"

try:
    with urllib.request.urlopen(url) as response:
        data = json.loads(response.read())
    # TODO 1: 打印用户名，格式：login: <data 里的 login>
    print(f"login: {data['login']}")
    # TODO 2: 打印公开仓库数，格式：public repos: <data 里的 public_repos>
    print(f"public repos: {data['public_repos']}")
    # TODO 3: 打印账号创建时间，格式：created at: <data 里的 created_at>
    print(f"created at: {data['created_at']}")
except Exception as e:
    print("出错了:", e)
