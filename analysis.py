import pandas as pd
import matplotlib.pyplot as plt

# Load student data
df = pd.read_csv("student_data.csv")

print("===== STUDENT PERFORMANCE ANALYSIS =====")
print(df)

# Average marks
avg_marks = df["Marks"].mean()
print("\nAverage Marks:", round(avg_marks, 2))

# Average attendance
avg_attendance = df["Attendance"].mean()
print("Average Attendance:", round(avg_attendance, 2))

# Top performer
top_student = df.loc[df["Marks"].idxmax()]
print("\nTop Performer:")
print(top_student)

# Create chart
plt.figure(figsize=(10,5))
plt.bar(df["Name"], df["Marks"])
plt.title("Student Marks Analysis")
plt.xlabel("Students")
plt.ylabel("Marks")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("student_marks_chart.png")
plt.show()