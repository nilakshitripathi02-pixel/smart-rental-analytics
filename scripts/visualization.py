import pandas as pd
import matplotlib.pyplot as plt

# CSV file load karna
data = pd.read_csv("data/rental_data.csv")

# Average Rent by City
avg_rent = data.groupby("Location")["Rent"].mean()

# Bar Chart
avg_rent.plot(kind="bar")

# Chart title aur labels
plt.title("Average Rent by City")
plt.xlabel("Location")
plt.ylabel("Average Rent")

# Graph show karna
plt.show()


# Pie Chart for BHK Distribution

bhk_count = data["BHK"].value_counts()

plt.figure(figsize=(6,6))

bhk_count.plot(
    kind="pie",
    autopct="%1.1f%%"
)

plt.title("BHK Distribution")

plt.ylabel("")

plt.show()