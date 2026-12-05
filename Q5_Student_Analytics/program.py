
import pandas as pd

n = int(input())

data = []

for i in range(n):
    record = input().split()
    name = record[0]
    marks = list(map(float, record[1:4]))
    attendance = float(record[4])

    average = sum(marks) / 3

    result = "Pass" if all(m >= 40 for m in marks) and attendance >= 75 else "Fail"

    data.append([name, *marks, attendance, average, result])

df = pd.DataFrame(
    data,
    columns=["Name", "Mark1", "Mark2", "Mark3",
             "Attendance", "Average", "Result"]
)

print(f"Class Average: {df['Average'].mean():.2f}")

topper = df.loc[df["Average"].idxmax(), "Name"]
print("Topper:", topper)

print("Number of Students Passed:", (df["Result"] == "Pass").sum())

failed = df.loc[df["Result"] == "Fail", "Name"].tolist()
print("Failed Students:", ", ".join(failed) if failed else "None")

df.to_csv("student_report.csv", index=False)
