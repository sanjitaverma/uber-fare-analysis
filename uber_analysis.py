import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
print("Script started")

df = pd.read_csv(r"C:\Users\ASUS\Downloads\archive.zip")

df = df.drop(columns=["Unnamed: 0"])

df = df.dropna()

df['pickup_datetime'] = pd.to_datetime(df['pickup_datetime'])

df = df[df['fare_amount'] > 0]

R = 6371  
lat1 = np.radians(df['pickup_latitude'])
lon1 = np.radians(df['pickup_longitude'])
lat2 = np.radians(df['dropoff_latitude'])
lon2 = np.radians(df['dropoff_longitude'])

dlat = lat2 - lat1
dlon = lon2 - lon1

a = np.sin(dlat/2)**2 + np.cos(lat1) * np.cos(lat2) * np.sin(dlon/2)**2
c = 2 * np.arcsin(np.sqrt(a))

df['distance_km'] = R * c
df = df[(df['distance_km'] > 0) & (df['distance_km'] < 100)]
print(df.head())
plt.figure()
plt.scatter(df['distance_km'], df['fare_amount'])
plt.xlabel("Distance (km)")
plt.ylabel("Fare Amount")
plt.title("Fare vs Distance")
plt.savefig("fare_vs_distance.png")
plt.show()

df['hour'] = df['pickup_datetime'].dt.hour

hourly_rides = df['hour'].value_counts().sort_index()

plt.figure()
hourly_rides.plot(kind='bar')
plt.xlabel("Hour")
plt.ylabel("Number of Rides")
plt.title("Peak Hour Analysis")
plt.savefig("peak_hour_analysis.png")
plt.show()

print("Analysis Completed")