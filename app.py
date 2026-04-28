import streamlit as st 
import pandas as pd 
import plotly.express as px
from streamlit_option_menu import option_menu 
#import option_menu #nav  bar
st.set_page_config(layout="wide")
st.title("Ecommerce file")
#loading data
df=pd.read_csv("ecom.csv")
#--------------NAVBAR---#
select=option_menu(
    menu_title=None,
    options=["Product","Customer_Id","City","Quantity"],
    #icons=["house","person","globe","bar_chart","table"],
    orientation="horizontal",
)
if select=="Product":
    st.title("Products")
    col1,col2,col3 =st.columns(3)
    col1.metric("Total Products", df["Product ID"].nunique())
    col2.metric("Total profit",df["Profit"].sum().round(2))
    col3.metric("Country", df["City"].nunique())
    st.dataframe(df.head(5000))


    