
def calculate_aqi(pm25, pm10, no2, so2, co, o3):

    aqi1 = (pm25 / 60) * 100
    aqi2 = (pm10 / 100) * 100
    aqi3 = (no2 / 80) * 100
    aqi4 = (so2 / 80) * 100
    aqi5 = (co / 2) * 100
    aqi6 = (o3 / 100) * 100

    # Find the highest pollutant score
    aqi = max(aqi1, aqi2, aqi3, aqi4, aqi5, aqi6)

    if aqi > 500:
        aqi = 500

    return round(aqi)


def classify_aqi(aqi):

    if aqi <= 50:
        return "Good"

    elif aqi <= 100:
        return "Satisfactory"

    elif aqi <= 200:
        return "Moderate"

    elif aqi <= 300:
        return "Poor"

    elif aqi <= 400:
        return "Very Poor"

    else:
        return "Severe"


# Predict tomorrow's AQI
def predict_aqi(aqi, temperature, air_density):

    if temperature > 35 and air_density < 1.0:
        aqi = aqi + 20

    elif temperature > 35:
        aqi = aqi + 10

    elif temperature < 20:
        aqi = aqi - 5

    if aqi > 500:
        aqi = 500

    if aqi < 0:
        aqi = 0

    return aqi


print("AIR QUALITY INDEX REFLEX AGENT")

pm25 = float(input("Enter PM2.5 concentration: "))
pm10 = float(input("Enter PM10 concentration: "))
no2 = float(input("Enter NO2 concentration: "))
so2 = float(input("Enter SO2 concentration: "))
co = float(input("Enter CO concentration: "))
o3 = float(input("Enter O3 concentration: "))

# Calculate current AQI
aqi = calculate_aqi(pm25, pm10, no2, so2, co, o3)

print("\nCurrent AQI:", aqi)

category = classify_aqi(aqi)
print("Air Quality:", category)

# Predict tomorrow's AQI
temperature = float(input("\nEnter temperature: "))
air_density = float(input("Enter air density: "))

tomorrow_aqi = predict_aqi(aqi, temperature, air_density)

print("\nPredicted Tomorrow AQI:", tomorrow_aqi)
print("Predicted Air Quality:", classify_aqi(tomorrow_aqi))

