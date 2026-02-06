import requests

url = "https://query.wikidata.org/sparql"
query = """
SELECT ?radius WHERE {
  wd:Q525 wdt:P2120 ?radius .
}
"""
params = {
    "query": query,
    "format": "json"  
}
headers = {
    "User-Agent": "BlenderPython/1.0"
}

request = requests.get(url, params=params, headers=headers, timeout=15)

data = request.json()
bindings = data["results"]["bindings"]

radius_km = float(bindings[0]["radius"]["value"])
print("Sun radius (km):", radius_km)
