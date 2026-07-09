import requests
schema=input("Enter the database schema: ")
english_query=input("Enter the English query: ")

prompt = """### Database Schema:
""" + schema + """
### Request:
""" + english_query + """
### SQL Query:
"""
response = requests.post(
    "http://localhost:8080/completion",
    json={
        "prompt": prompt,
        "n_predict": 128,
        "temperature": 0.0,
        "stop": ["###"]
    }
)

sql = response.json()["content"].strip()
print(sql)