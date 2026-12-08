import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("students.csv")

print("STUDENT DATA")
print(df)

print("STUDENT DATA")
print(df)

# Subjects
subjects = ["math", "science", "english", "computer"]

# Calculate total and average
df["Total"] = df[subjects].sum(axis=1)
df["Average"] = df[subjects].mean(axis=1)

print("\nSTUDENT RESULTS")
print(df[["name", "Total", "Average"]])

# Find top 5 students
top_students = df.sort_values(
    by="Average", ascending=False
)

print("\nTOP 5 STUDENTS")
print(top_students[["name", "Average"]].head(5))

# Subject-wise average
subject_average = df[subjects].mean()

print("\nSUBJECT AVERAGES")
print(subject_average)

# Calculate pass percentage
df["Result"] = df[subjects].ge(40).all(axis=1)

passed = df["Result"].sum()
total_students = len(df)

percentage = (passed / total_students) * 100

print("\nPASSING STATISTICS")
print("Passed:", passed)
print("Total Students:", total_students)
print("Pass Percentage:", percentage)

# Subject-wise bar graph
plt.figure(figsize=(8, 5))
subject_average.plot(kind="bar")

plt.title("Subject-wise Average Marks")
plt.xlabel("Subjects")
plt.ylabel("Average Marks")

plt.tight_layout()
plt.savefig("subject_analysis.png")
plt.show()

# Student performance graph
plt.figure(figsize=(10, 5))
plt.bar(df["name"], df["Average"])

plt.title("Student-wise Average Marks")
plt.xlabel("Students")
plt.ylabel("Average Marks")

plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("student_performance.png")
plt.show()
