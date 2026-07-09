import requests

prompt = """### Database Schema:
CREATE TABLE salesperson (
    salesperson_id INT,
    name TEXT,
    region TEXT
);

CREATE TABLE timber_sales (
    sales_id INT,
    salesperson_id INT,
    volume REAL,
    sale_date DATE
);

### Request:
What is the total volume of timber sold by each salesperson, sorted by salesperson?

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