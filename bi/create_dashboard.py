"""Create an AdventureWorks dashboard in a locally configured Metabase v0.52."""
import getpass
import json
import urllib.request
import urllib.error

BASE = "http://localhost:3000/api"
def request(path, body=None, method=None):
    headers = {"Content-Type": "application/json"}
    if session:
        headers["X-Metabase-Session"] = session
    req = urllib.request.Request(BASE + path,
        data=None if body is None else json.dumps(body).encode(),
        headers=headers, method=method)
    with urllib.request.urlopen(req, timeout=60) as response:
        return json.load(response)

session = None
session = request("/session", {"username": input("Metabase email: "),
                              "password": getpass.getpass("Metabase password: ")})["id"]
dbs = request("/database")
dbs = dbs["data"] if isinstance(dbs, dict) else dbs
for db in dbs:
    print(db["id"], db["name"])
database = int(input("AdventureWorks database ID: "))
dashboard = request("/dashboard", {"name": "AdventureWorks | Business Analytics",
    "description": "Commercial and shipping performance from the educational dataset."})
specs = [
    ("Revenue", "SELECT SUM(revenue) AS revenue FROM sales_metrics", "scalar"),
    ("Profit", "SELECT SUM(profit) AS profit FROM sales_metrics", "scalar"),
    ("Cost", "SELECT SUM(cost) AS cost FROM sales_metrics", "scalar"),
    ("Margin (%)", "SELECT ROUND(100*SUM(profit)/NULLIF(SUM(revenue),0),2) AS margin FROM sales_metrics", "scalar"),
    ("Monthly profit", "SELECT date_trunc('month',sale_date)::date AS month,SUM(profit) AS profit FROM sales_metrics GROUP BY 1 ORDER BY 1", "line"),
    ("Profit by brand", "SELECT brand,SUM(profit) AS profit FROM sales_metrics GROUP BY 1 ORDER BY 2 DESC", "bar"),
    ("Shipping days by brand", "SELECT brand,ROUND(AVG(shipping_days),2) AS days FROM sales_metrics GROUP BY 1 ORDER BY 2", "bar"),
    ("Units sold by product", "SELECT product,SUM(quantity) AS units FROM sales_metrics GROUP BY 1 ORDER BY 2 DESC LIMIT 10", "bar"),
]
cards = []
for i, (name, sql, display) in enumerate(specs):
    card = request("/card", {"name": name, "display": display,
        "dataset_query": {"database": database, "type": "native", "native": {"query": sql}},
        "visualization_settings": {}, "description": "AdventureWorks educational dataset"})
    if i < 4:
        row, col, w, h = 0, i*6, 6, 3
    else:
        row, col, w, h = 3+((i-4)//2)*6, ((i-4)%2)*12, 12, 6
    cards.append({"id": -(i+1), "card_id": card["id"], "row": row, "col": col,
                  "size_x": w, "size_y": h, "parameter_mappings": [], "visualization_settings": {}})
request(f"/dashboard/{dashboard['id']}", {"dashcards": cards}, method="PUT")
print(f"Dashboard: http://localhost:3000/dashboard/{dashboard['id']}")
