
import requests
import matplotlib.pyplot as plt

# API endpoint (replace with the actual student API URL)
url = "https://your-api-url.com/students"

# Fetch data
response = requests.get(url, timeout=30)
response.raise_for_status()

students = response.json()

# Extract student names and scores
names = [student["name"] for student in students]
scores = [student["score"] for student in students]

# Calculate average
average = sum(scores) / len(scores) if scores else 0

print("Student Scores:", scores)
print("Average Score:", round(average, 2))

# Create bar chart
plt.bar(names, scores)

plt.xlabel("Students")
plt.ylabel("Test Scores")
plt.title("Student Test Scores")

plt.axhline(
    y=average,
    linestyle="--",
    label=f"Average: {average:.2f}"
)

plt.legend()
plt.show()
