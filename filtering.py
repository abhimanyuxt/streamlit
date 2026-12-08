import streamlit as st 
import pandas as pd 

data = {
    "Product": ["Pizza", "Pasta", "Burger", "Pizza", "Pasta"],
    "Region": ["North", "South", "North", "East", "North"],
    "Sales": [25000, 18000, 12000, 30000, 15000]
}

df = pd.DataFrame(data)

region = st.selectbox(
    "Select Region",
    df["Region"].unique()
)
filtered_df = df[df["Region"] == region]
st.dataframe(filtered_df)

st.metric("Sales",filtered_df["Sales"].sum(),delta="12%")

products=st.multiselect(
    "Select products",
    df["Product"].unique()
)
if products:
    filter_df = df[df["Product"].isin(products)]
else:
    filter_df = df

st.dataframe(filter_df)

st.metric("Filtered Sales", filter_df["Sales"].sum())

start_date=st.date_input("Start Date ")
end_date =st.date_input("End Date ")