
import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_csv("Sleep_health_and_lifestyle_dataset.csv")

sleep_scores = []
categories = []
wellbeing = []

# Calculate Sleep Score for every person
for i in range(len(data)):

    duration = data["Sleep Duration"][i]
    quality = data["Quality of Sleep"][i]
    stress = data["Stress Level"][i]
    activity = data["Physical Activity Level"][i]
    disorder = data["Sleep Disorder"][i]

    duration_score = 100 - abs(duration - 8) * 20
    quality_score = quality * 10
    stress_score = (10 - stress) * 10
    activity_score = min(activity / 60 * 100, 100)

    if pd.isna(disorder) or disorder == "None":
        disorder_score = 100
    else:
        disorder_score = 50

    # Calculate final Sleep Score
    score = (duration_score * 0.30 +
             quality_score * 0.30 +
             stress_score * 0.20 +
             activity_score * 0.10 +
             disorder_score * 0.10)

    sleep_scores.append(round(score, 1))

    if score >= 80:
        categories.append("Good")
    elif score >= 60:
        categories.append("Moderate")
    else:
        categories.append("Needs Improvement")

    if stress >= 7:
        wellbeing.append("High Stress")
    elif score >= 80:
        wellbeing.append("Good Wellbeing")
    else:
        wellbeing.append("Needs Improvement")


# Add results to the dataset
data["Sleep Score"] = sleep_scores
data["Sleep Category"] = categories
data["Wellbeing"] = wellbeing

# Display results
print("\nSleep Score Analysis")
print(data[["Sleep Score", "Sleep Category", "Wellbeing"]].head(10))

print("\nCategory Count:")
print(data["Sleep Category"].value_counts())

data.to_csv("sleep_score_results.csv", index=False)

print("\nResults saved successfully!")

data["Sleep Category"].value_counts().plot(kind="bar")

plt.title("Sleep Score Categories")
plt.xlabel("Sleep Category")
plt.ylabel("Number of People")

plt.show()

