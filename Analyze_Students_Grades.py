import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import plotly.express as px
import plotly.graph_objects as go

df = pd.read_csv("students_grades.csv")
df["Average"] = df[["Math","English","Science"]].mean(axis=1)

# Distribution of Average Scores
plt.figure(figsize=(10,6))
sns.histplot(df["Average"], kde=True)
plt.title("Distribution of Student Average Scores")
plt.show()

# Subject Correlation Heatmap
plt.figure(figsize=(8,6))
sns.heatmap(df[["Math","English","Science"]].corr(), annot=True)
plt.title("Subject Correlation Heatmap")
plt.show()

# Top 10 Students Interactive Bar
top10 = df.sort_values("Average", ascending=False).head(10)
fig = px.bar(top10, x="Name", y="Average", text="Average", title="Top 10 Students Performance")
fig.show()

# Topper
topper = df.loc[df["Average"].idxmax()]
print("\nTop Student:", topper["Name"])
# Compute Average
df["Average"] = df[["Math","English","Science"]].mean(axis=1).round(2)

# -------------------- Interactive Table --------------------
fig = go.Figure(data=[go.Table(
    header=dict(
        values=["Name", "Math", "English", "Science", "Average"],
        fill_color='paleturquoise',
        align='center',
        font=dict(size=14, color='black')
    ),
    cells=dict(
        values=[
            df["Name"],
            df["Math"],
            df["English"],
            df["Science"],
            df["Average"]
        ],
        fill_color='lavender',
        align='center',
        font=dict(size=12)
    )
)])

fig.update_layout(title_text="Student Grades and Averages", title_x=0.5)
fig.show()