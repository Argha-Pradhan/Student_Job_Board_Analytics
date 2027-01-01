
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("applications_cleaned.csv")

# Q1: Hires per 100 applications by source and role
q1 = df.groupby(["role_category", "source"]).agg(
    applications=("application_id", "count"),
    hires=("hired", lambda x: (x == "yes").sum())
).reset_index()

q1["hire_rate"] = q1["hires"] / q1["applications"] * 100



heatmap_data = q1.pivot(
    index="role_category",
    columns="source",
    values="hire_rate"
)

fig, ax = plt.subplots(figsize=(9, 5))

im = ax.imshow(heatmap_data, cmap="YlGnBu", aspect="auto")

ax.set_xticks(range(len(heatmap_data.columns)))
ax.set_xticklabels(heatmap_data.columns)

ax.set_yticks(range(len(heatmap_data.index)))
ax.set_yticklabels(heatmap_data.index)

# Display values inside cells
for i in range(len(heatmap_data.index)):
    for j in range(len(heatmap_data.columns)):
        value = heatmap_data.iloc[i, j]
        if pd.notna(value):
            ax.text(j, i, f"{value:.1f}", ha="center", va="center")

plt.colorbar(im, ax=ax, label="Hires per 100 applications")
ax.set_title("Q1: Hiring Rate by Source and Role Category")
ax.set_xlabel("Application Source")
ax.set_ylabel("Role Category")

plt.tight_layout()
plt.savefig("Q1_hiring_rate_heatmap.png", dpi=200)
plt.show()



# Q2: Shortlisting rate by steps completed
df["step_group"] = df["steps_done"].apply(
    lambda x: "All 4 Steps" if x == 4 else "Fewer than 4 Steps"
)

q2 = df.groupby("step_group")["shortlisted"].apply(
    lambda x: (x == "yes").mean() * 100
)

q2 = q2.reindex(["Fewer than 4 Steps", "All 4 Steps"])

q2.plot(kind="bar", figsize=(7, 5))

plt.title("Q2: Shortlisting Rate by Steps Completed")
plt.ylabel("Shortlisting Rate (%)")
plt.xlabel("Application Progress")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("Q2_shortlisting_rate.png", dpi=200)
plt.show()


# Q3: Paid vs unpaid reply outcomes
df["stipend_type"] = df["stipend_inr_month"].apply(
    lambda x: "Paid" if x > 0 else "Unpaid"
)

q3 = df.groupby("stipend_type").agg(
    average_reply=("days_to_first_reply", "mean"),
    no_reply_rate=("days_to_first_reply",
                   lambda x: x.isna().mean() * 100)
)

q3 = q3.reindex(["Paid", "Unpaid"])

fig, axes = plt.subplots(1, 2, figsize=(10, 5))

q3["average_reply"].plot(kind="bar", ax=axes[0])
axes[0].set_title("Average First Reply Time")
axes[0].set_ylabel("Days")
axes[0].tick_params(axis="x", rotation=0)

q3["no_reply_rate"].plot(kind="bar", ax=axes[1])
axes[1].set_title("No-Reply Rate")
axes[1].set_ylabel("Applications (%)")
axes[1].tick_params(axis="x", rotation=0)

plt.tight_layout()
plt.savefig("Q3_reply_analysis.png", dpi=200)
plt.show()
