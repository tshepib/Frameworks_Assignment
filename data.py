# Load the data
import pandas as pd

# Load the metadata.csv file
df = pd.read_csv('metadata.csv', low_memory=False)

# Display the first few rows
df.head()

# Check the shape of the DataFrame
print("Shape:", df.shape)

# View column names
print("Columns:", df.columns.tolist())

# Check data types
print("Data Types:\n", df.dtypes)

# Check missing values in important columns
important_cols = ['title', 'abstract', 'authors', 'publish_time', 'journal']
missing_summary = df[important_cols].isnull().sum()
print("Missing Values:\n", missing_summary)

# Describe numerical columns
df.describe()

# Summary of all columns including object types
df.describe(include='all')

# Check percentage of missing values per column
missing_percent = df.isnull().mean().sort_values(ascending=False) * 100
print("Missing Value Percentage:\n", missing_percent)

high_missing = missing_percent[missing_percent > 50]
print("Columns with >50% missing values:\n", high_missing)

df_cleaned = df.drop(columns=high_missing.index)


df_cleaned = df_cleaned.dropna(subset=['title', 'abstract'])
df_cleaned['journal'] = df_cleaned['journal'].fillna('Unknown Journal')
df_cleaned['authors'] = df_cleaned['authors'].fillna('Unknown Authors')

df_cleaned['publish_time'] = pd.to_datetime(df_cleaned['publish_time'], errors='coerce')
df_cleaned = df_cleaned.dropna(subset=['publish_time'])

df_cleaned['publish_year'] = df_cleaned['publish_time'].dt.year
df_cleaned['abstract_word_count'] = df_cleaned['abstract'].apply(lambda x: len(str(x).split()))
df_cleaned['title_length'] = df_cleaned['title'].apply(lambda x: len(str(x)))
print("Cleaned DataFrame shape:", df_cleaned.shape)
print("Remaining missing values:\n", df_cleaned.isnull().sum())
df_cleaned.head()
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Title and description
st.title("Simple Streamlit Dashboard")
st.markdown("This app demonstrates basic layout, widgets, data display, and visualizations using Streamlit.")
# Dropdown menu
option = st.selectbox("Choose a dataset", ["Iris", "Tips"])

# Slider
num_rows = st.slider("Number of rows to display", min_value=5, max_value=50, value=10)

# Load sample data
if option == "Iris":
    df = pd.read_csv("https://raw.githubusercontent.com/mwaskom/seaborn-data/master/iris.csv")
else:
    df = pd.read_csv("https://raw.githubusercontent.com/mwaskom/seaborn-data/master/tips.csv")

# Display data
st.subheader("Sample Data")
st.dataframe(df.head(num_rows))

# Simple visualization
st.subheader("Data Visualization")
fig, ax = plt.subplots()
if option == "Iris":
    ax.hist(df["sepal_length"], bins=20, color="skyblue")
    ax.set_title("Sepal Length Distribution")
else:
    ax.scatter(df["total_bill"], df["tip"], color="green")
    ax.set_title("Total Bill vs Tip")

st.pyplot(fig)

streamlit run app.py
# Fetch weather data from API
def get_weather(city):
    """
    Retrieves weather data for a given city using OpenWeatherMap API.
    Returns temperature, humidity, and description.
    """
    ...