import requests


response = requests.post(
    "http://localhost:8080/search",
    json={
        "query_text": "artificial intelligence",
        "top_k": 3
    }
)

print(response.json())