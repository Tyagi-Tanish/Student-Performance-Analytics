import pandas as pd
import matplotlib.pyplot as plt

# Load student data
df = pd.read_csv("data.csv")

# ================================
# 1. Average Marks per Student
# ================================
avg_marks = df.groupby("Name")["Marks"].mean()

plt.figure()
avg_marks.plot(kind="bar", title="Average Marks per Student")
plt.xlabel("Student")
plt.ylabel("Marks")
plt.tight_layout()

# SAVE IMAGE
plt.savefig("average_marks.png")
plt.close()

# ================================
# 2. Subject-wise Performance
# ================================
subject_avg = df.groupby("Subject")["Marks"].mean()

plt.figure()
subject_avg.plot(kind="pie", autopct="%1.1f%%", title="Subject-wise Performance")
plt.ylabel("")
plt.tight_layout()

# SAVE IMAGE
plt.savefig("subject_performance.png")
plt.close()

# ================================
# 3. Attendance Trend
# ================================
attendance = df.groupby("Name")["Attendance"].mean()

plt.figure()
attendance.plot(kind="line", marker="o", title="Average Attendance per Student")
plt.xlabel("Student")
plt.ylabel("Attendance (%)")
plt.tight_layout()

# SAVE IMAGE
plt.savefig("attendance_trend.png")
plt.close()

# ================================
# 4. Top Performer
# ================================
topper = avg_marks.idxmax()
top_score = avg_marks.max()

print("Top Performer:", topper)
print("Average Marks:", round(top_score, 2))

# ================================
# 5. Pass / Fail Analysis
# ================================
df["Result"] = df["Marks"].apply(lambda x: "Pass" if x >= 40 else "Fail")
result_summary = df.groupby("Result").size()

print("\nPass / Fail Summary:")
print(result_summary)
