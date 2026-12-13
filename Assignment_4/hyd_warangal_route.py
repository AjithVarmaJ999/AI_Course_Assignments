
import requests
import folium

# Coordinates of Hyderabad and Warangal
hyderabad = [17.3850, 78.4867]
warangal = [17.9689, 79.5941]

# Get route from OSRM
url = "https://router.project-osrm.org/route/v1/driving/78.4867,17.3850;79.5941,17.9689?overview=full&geometries=geojson"

response = requests.get(url)
data = response.json()

# Get distance and time
route = data["routes"][0]

distance = route["distance"] / 1000
time = route["duration"] / 60

print("Route: Hyderabad to Warangal")
print("Distance:", round(distance, 2), "km")
print("Travel Time:", round(time, 2), "minutes")

# Create map without default tiles
my_map = folium.Map(location=hyderabad, zoom_start=8, tiles=None)

# Add Esri map background
folium.TileLayer(
    tiles="https://server.arcgisonline.com/ArcGIS/rest/services/World_Street_Map/MapServer/tile/{z}/{y}/{x}",
    attr="Tiles © Esri",
    name="Esri World Street Map"
).add_to(my_map)

# Mark Hyderabad
folium.Marker(hyderabad, popup="Hyderabad").add_to(my_map)

# Mark Warangal
folium.Marker(warangal, popup="Warangal").add_to(my_map)

coordinates = route["geometry"]["coordinates"]

points = []

for point in coordinates:
    points.append([point[1], point[0]])

folium.PolyLine(points, color="blue", weight=5).add_to(my_map)

my_map.save("route_map.html")

print("Map saved successfully!")
