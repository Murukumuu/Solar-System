import bpy
import requests

#Retrive Data
url = "https://query.wikidata.org/sparql"

# ===============================
# Planets
# ===============================
Sun = "Q525"
Earth = "Q2"
Moon = "Q405"
Mercury = "Q308"
Venus = "Q313"
Mars = "Q111"
Jupiter = "Q319"
Saturn = "Q193"
Uranus = "Q324"
Neptune = "Q332"

NPlanet = "Mars" #switch
Planet = Mars #switch

# ===============================
# Choose what you want to fetch
# ===============================
Radius = "P2120"   # radius
Axis   = "P2233"   # semi-major axis

Distance = Radius #switch

# ===============================
# Build query
# ===============================
query = f"""
SELECT ?value WHERE {{
  wd:{Planet} wdt:{Distance} ?value .
}}
"""

params = {
    "query": query,
    "format": "json"  
}
headers = {
    "User-Agent": "BlenderPython/1.0"
}

# ===============================
# Send request
# ===============================
request = requests.get(url, params=params, headers=headers, timeout=15)
request.raise_for_status()
data = request.json()

# ===============================
# Extract result
# ===============================
bindings = data["results"]["bindings"]
value = float(bindings[0]["value"]["value"])


#Scaling
AU_TO_BU = 300.0  #1 AU = 300 Blender units
PLANET_MULT = 3_500_000.0 # exaggerate planet size (visible next to orbit) 
METERS_TO_BU = 1 / 1_000_000_000 #convert meters -> 1 BU = 1,000,000 km 
if Planet == Sun:
    PLANET_MULT *= 0.025 #shrink sun visually 
    print('hello')
elif Planet in {Jupiter, Saturn, Uranus, Neptune}:
    PLANET_MULT *= 2.0


if Distance == Radius:
    planet_radius = value * METERS_TO_BU * PLANET_MULT 
    bpy.ops.mesh.primitive_uv_sphere_add(segments=12, ring_count=8, radius=planet_radius, enter_editmode=False, align='WORLD', location=(0, 0, 0), scale=(1, 1, 1))
    print(planet_radius)
elif Distance == Axis:
    orbit_radius = value * AU_TO_BU
    bpy.ops.curve.primitive_bezier_circle_add(radius=orbit_radius, enter_editmode=False, align='WORLD', location=(0, 0, 0), scale=(1, 1, 1))

#Autonaming
if Distance == Radius:
    bpy.context.object.name = NPlanet
elif Distance == Axis:
    bpy.context.object.name = f"{NPlanet} Orbit"
