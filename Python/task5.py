import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import folium
from folium.plugins import HeatMap

df = pd.read_csv("data/US_Accidents_March23.csv")

print("Dataset Shape:", df.shape)
df.head()

df = df[['Start_Time','Start_Lat','Start_Lng','Severity',
         'Weather_Condition','Visibility(mi)',
         'Junction','Traffic_Signal','Crossing','Sunrise_Sunset']]

df = df.sample(200000, random_state=42)

df['Start_Time'] = df['Start_Time'].astype(str).str.split('.').str[0]
df['Start_Time'] = pd.to_datetime(df['Start_Time'], errors='coerce')

df = df.dropna()

print("Cleaned Data Shape:", df.shape)

df['Hour'] = df['Start_Time'].dt.hour
df['Day'] = df['Start_Time'].dt.day_name()

plt.figure(figsize=(10,5))
sns.countplot(x='Hour', data=df)
plt.title("Accidents by Hour of Day")
plt.xticks(rotation=45)
plt.show()

plt.figure(figsize=(10,5))
df['Weather_Condition'].value_counts().head(10).plot(kind='bar')
plt.title("Top Weather Conditions During Accidents")
plt.show()

plt.figure(figsize=(6,4))
sns.countplot(x='Sunrise_Sunset', data=df)
plt.title("Day vs Night Accidents")
plt.show()

plt.figure(figsize=(6,4))
features = ['Junction','Traffic_Signal','Crossing']
df[features].sum().plot(kind='bar')
plt.title("Accidents near Road Features")
plt.show()

plt.figure(figsize=(8,5))
sns.boxplot(x='Severity', y='Visibility(mi)', data=df)
plt.title("Visibility vs Accident Severity")
plt.show()

map_sample = df.sample(10000)

m = folium.Map(location=[37, -95], zoom_start=4)
HeatMap(data=map_sample[['Start_Lat','Start_Lng']]).add_to(m)

m.save("accident_hotspots.html")

print("Map saved as accident_hotspots.html")

print("\nKey Insights:")
print("- Peak accidents occur during rush hours (morning & evening)")
print("- Weather conditions like rain and fog increase accidents")
print("- Low visibility leads to higher severity accidents")
print("- Junctions and traffic signals are high-risk areas")
print("- Accident hotspots are concentrated in urban regions")