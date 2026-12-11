import pandas as pd
import streamlit as st

st.set_page_config(page_title="My Data Quest", layout="wide")

# 1. THE QUESTION
st.title("🐾 If you opened a zoo, which three animals would you include?")
st.caption("By Layannnnn & lunaaaa • Dataset: Pet Shelter")


# 2. LOAD & CLEAN THE DATA (Stage 3)
@st.cache_data
def load_and_clean_data():
  df = pd.read_csv("pet_shelter.csv")
  df = df.drop_duplicates()

  # Clean text columns (fixes inconsistent color/species names)
  for col in df.select_dtypes(include="object").columns:
    df[col] = df[col].astype(str).str.strip().str.title()
    df[col] = df[col].replace({"Nan": "Still Waiting", "None": "Still Waiting"})

  # Clean numeric columns (fills missing ages & removes negative numbers)
  for col in df.select_dtypes(include="number").columns:
    df[col] = df[col].fillna(df[col].median())
    df = df[df[col] >= 0]

  return df


df = load_and_clean_data()

# Automatically detect the species/animal column and color column
species_col = df.columns[1]  # Based on your CSV screenshot, column 2 is Species
color_col = df.columns[4]  # Based on your CSV screenshot, column 5 is Color
age_col = df.columns[2]  # Based on your CSV screenshot, column 3 is Age

# 3. BUILD YOUR CHARTS (Stage 4 - 4 elements for Chart Wizard badge!)
st.subheader("1. Total Shelter Animals Analyzed")
st.metric(label="Total Clean Records", value=len(df))

st.subheader("2. Most Common Animal Species (Top Candidates for Our Zoo)")
st.bar_chart(df[species_col].value_counts())

st.subheader("3. Animal Colors Distribution")
st.bar_chart(df[color_col].value_counts())

st.subheader("4. Average Age by Animal Species")
st.line_chart(df.groupby(species_col)[age_col].mean())

st.subheader("5. Squeaky Clean Pet Shelter Dataset")
st.dataframe(df)