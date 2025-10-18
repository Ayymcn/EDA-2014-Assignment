import requests
import pandas as pd # Used to store and prepare data
# !pip install matplotlib (only used to download the module as Jupyter Notebook didn't recognise it) 
import matplotlib.pyplot as plt # Used in the data visualisation part 

                     # FETCHING DATA PART:
# My API key
key = "479125b1277c7a24ffb5a10bf4ca3d1d"

# Cities I want to look up
cities = ["London", "Manchester", "Cardiff", "Paris", "Moscow", "Greenland", "Tiksi", "Managua"]

# Website link
web_link = "https://api.openweathermap.org/data/2.5/weather"

# Data collection
weather_data = []

# Iterating to find the wanted cities
for city in cities:
    params = {
        'q': city,
        'appid': key,
        'units': 'metric' # Fetching temperature in celcus
    }
    response = requests.get(web_link, params = params)

    if response.status_code == 200:
        data = response.json()
        # Extracting relevant informations
        weather_data.append({
            'City': city,
            'Temperature (C)': data['main']['temp'],
            'Humidity (%)': data['main']['humidity'],
            'Weather': data['weather'][0]['description']
        })
    else:
        print(f"Failed to find data for {city}: {response.status_code}")

# Creating a data frame
weather_df = pd.DataFrame(weather_data)

# Saving it to a CSV file
weather_df.to_csv("weather_data.csv", index = False)

print("Weather data saved to 'weather_data.csv'")

               #PREPARING DATA PART:
# Loading the data
weather_df = pd.read_csv("weather_data.csv")

#Displaying the first few rows to understand the structure
print("Data Preview: ")
print(weather_df)

# Checking for null values
print("\nMissing Values: ")
print(weather_df.isnull().sum())

# Basic infos about the data
print("\nData Info: ")
print(weather_df.info())

# Summary statistics
print("\nSummary Statistics: ")
print(weather_df.describe())

            #ClEANING DATA PART
# Checking for missing values
print("\nChecking for missing values:")
print(weather_df.isnull().sum())
weather_df.dropna(inplace=True)  # Drop rows with missing values

# Filtering temperature and Humidity
print("\nFiltering out outliers:")
weather_df = weather_df[(weather_df['Temperature (C)'] >= -50) & (weather_df['Temperature (C)'] <= 50)]
weather_df = weather_df[(weather_df['Humidity (%)'] >= 0) & (weather_df['Humidity (%)'] <= 100)]

# Normalizing text data
weather_df['Weather'] = weather_df['Weather'].str.lower()  # Convert to lowercase for consistency

# Removing duplicates
weather_df.drop_duplicates(inplace=True)

print("\nCleaned Data:")
print(weather_df)

# Save the cleaned data to a new file
weather_df.to_csv("cleaned_weather_data.csv", index=False)
print("\nCleaned data saved to 'cleaned_weather_data.csv'.")

            #TRANSFORMING DATA PART
# Adding Derived Columns

# Feels-like temperature approximation
# A simple example: adjust temperature based on humidity
weather_df['Feels-Like (C)'] = weather_df['Temperature (C)'] - (weather_df['Humidity (%)'] / 100 * 2)

# Categorise weather into broader categories
def categorise_weather(desc):
    if 'clear' in desc:
        return 'Clear'
    elif 'cloud' in desc:
        return 'Cloudy'
    elif 'rain' in desc:
        return 'Rainy'
    elif 'snow' in desc:
        return 'Snowy'
    else:
        return 'Other'

weather_df['Weather Category'] = weather_df['Weather'].apply(categorise_weather)

# Classify temperature range
def classify_temperature(temp):
    if temp < 5:
        return 'Cold'
    elif 5 <= temp <= 25:
        return 'Moderate'
    else:
        return 'Hot'

weather_df['Temperature Range'] = weather_df['Temperature (C)'].apply(classify_temperature)

# Display the transformed dataset
print("\nTransformed Data:")
print(weather_df)

# Save the transformed data to a new file
weather_df.to_csv("transformed_weather_data.csv", index=False)
print("\nTransformed data saved to 'transformed_weather_data.csv'.")

             #DATA VISUALISATION PART
# Plot 1: Simple Bar Graph - Temperature by City
def plot_temp_by_city(weather_df):
    plt.figure(figsize=(10, 5))
    plt.bar(weather_df['City'], weather_df['Temperature (C)'], color='skyblue')
    plt.title('Temperature by City')
    plt.xlabel('City')
    plt.ylabel('Temperature (C)')
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig("temperature_by_city.png")  # Save the plot
    plt.show()
plot_temp_by_city(weather_df)

# Plot 2: Subplot (Line + Bar) - Temperature and Humidity by City
fig, ax1 = plt.subplots(figsize=(10, 5))

# Bar for temperature
ax1.bar(weather_df['City'], weather_df['Temperature (C)'], color='orange', label='Temperature (C)')
ax1.set_ylabel('Temperature (C)', color='orange')
ax1.tick_params(axis='y', labelcolor='orange')

# Line for humidity
ax2 = ax1.twinx()
ax2.plot(weather_df['City'], weather_df['Humidity (%)'], color='blue', marker='o', label='Humidity (%)')
ax2.set_ylabel('Humidity (%)', color='blue')
ax2.tick_params(axis='y', labelcolor='blue')

plt.title('Temperature and Humidity by City')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("temperature_and_humidity_by_city.png")  # Save the plot
plt.show()

# Plot 3: Scatter Plot - Temperature vs. Humidity
def scatter_temp_vs_hum(weather_df):
    plt.figure(figsize=(8, 5))
    plt.scatter(weather_df['Temperature (C)'], weather_df['Humidity (%)'],              color='green', s=100, alpha=0.7)
    plt.title('Temperature vs. Humidity')
    plt.xlabel('Temperature (C)')
    plt.ylabel('Humidity (%)')
    plt.grid(True, linestyle='--', alpha=0.6)
    plt.tight_layout()
    plt.savefig("temperature_vs_humidity.png")  # Save the plot
    plt.show()
scatter_temp_vs_hum(weather_df)