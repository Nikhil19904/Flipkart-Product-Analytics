import streamlit as st
import pandas as pd
from io import BytesIO

# Page Configuration
st.set_page_config(
    page_title="My First Streamlit App",
    page_icon="📊",
    layout="wide"
)


# main title
st.title("welcome to streamlit")

# header
st.header("My first data application")

# subheader
st.subheader("Learning Streamlit")

# normal text
st.write("Hello! I am learning Streamlit for Data Analytics.")

# Markdown
st.markdown("**Streamlit is a Python framework for building web applications.**")

# Caption
st.caption("My first Streamlit application")

# Divider
st.divider()

# Success Message
st.success("Application is running successfully!")

# Information Message
st.info("Let's learn Streamlit step by step.")

import streamlit as st

st.sidebar.title("Navigation")

page = st.sidebar.selectbox(
    "Select Page",
    ["Home", "Products", "Analytics", "About"]
)

st.write("Selected Page:", page)

import streamlit as st

st.title("Product Analytics")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Total Products", "20,000")

with col2:
    st.metric("Categories", "222")

with col3:
    st.metric("Database", "MySQL")
    
    import streamlit as st

with st.container(border=True):

    st.header("Product Information")

    st.write("Product Name: Running Shoes")

    st.write("Brand: Adidas")

    st.metric("Retail Price", "₹2,999")
    
    import streamlit as st

tab1, tab2, tab3 = st.tabs(
    ["Products", "Categories", "Brands"]
)

with tab1:
    st.header("Product Analysis")
    st.write("Product information here.")

with tab2:
    st.header("Category Analysis")
    st.write("Category information here.")

with tab3:
    st.header("Brand Analysis")
    st.write("Brand information here.")
    
    import streamlit as st

with st.expander("View Product Details"):

    st.write("Product: Running Shoes")

    st.write("Brand: Adidas")

    st.write("Retail Price: ₹2,999")

    st.write("Rating: 4.5")
    
import streamlit as st

placeholder = st.empty()

placeholder.info("Waiting for update...")

if st.button("Update Message"):

    placeholder.success(
        "Data updated successfully!"
    )
    

import streamlit as st

# Page Configuration
st.set_page_config(
    page_title="Streamlit Layout Practice",
    page_icon="📊",
    layout="wide"
)

# Main Title
st.title("Flipkart Product Analytics")
st.write("Streamlit Layout Components Practice")

st.divider()

# 1. SIDEBAR
st.sidebar.title("Navigation")

selected_page = st.sidebar.selectbox(
    "Select Page",
    ["Home", "Products", "Categories", "Brands"]
)

st.sidebar.info(f"Selected: {selected_page}")

# 2. COLUMNS
st.header("Dashboard Overview")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Total Products", "20,000")

with col2:
    st.metric("Categories", "222")

with col3:
    st.metric("Database", "MySQL")

# 3. CONTAINER
st.header("Product Information")

with st.container(border=True):

    st.subheader("Sample Product")

    st.write("Product Name: Running Shoes")
    st.write("Brand: Adidas")
    st.write("Retail Price: ₹2,999")
    st.write("Discounted Price: ₹1,999")

# 4. TABS
st.header("Product Analysis")

tab1, tab2, tab3 = st.tabs(
    ["Products", "Categories", "Brands"]
)

with tab1:
    st.write("Product Analysis Section")

with tab2:
    st.write("Category Analysis Section")

with tab3:
    st.write("Brand Analysis Section")

# 5. EXPANDER
st.header("Additional Details")

with st.expander("View More Product Details"):

    st.write("Product Rating: 4.5")
    st.write("Availability: Not Available")
    st.write("Discount Amount: ₹1,000")

# 6. EMPTY
st.header("Dynamic Message")

placeholder = st.empty()

placeholder.info("Waiting for update...")

if st.button("Update Message"):
    placeholder.success("Data updated successfully!")

st.divider()

st.caption("Streamlit Learning Project | Nikhil")


# Button Widget

if st.button("Click Me"):
    st.success("Button Clicked Successfully!")
    
    st.selectbox(
    "Select Category",
    ["Clothing", "Footwear", "Electronics", "Books"]
)
    
    # Selectbox Widget

category = st.selectbox(
    "Select Product Category",
    ["Clothing", "Footwear", "Electronics", "Books"]
)

st.write("Selected Category:", category)

st.multiselect(
    "Select Brands",
    ["Nike", "Adidas", "Puma", "Samsung"]
)

# Multiselect Widget

brands = st.multiselect(
    "Select Multiple Brands",
    ["Nike", "Adidas", "Puma", "Samsung", "Apple"]
)

st.write("Selected Brands:", brands)

if brands:
    st.success(f"{len(brands)} brands selected!")
else:
    st.info("Please select at least one brand.")
    
    st.slider(
    "Select Rating",
    min_value=0.0,
    max_value=5.0,
    value=3.0,
    step=0.5
)
    
    # Slider Widget

rating = st.slider(
    "Select Minimum Product Rating",
    min_value=0.0,
    max_value=5.0,
    value=3.0,
    step=0.5
)

st.write("Selected Rating:", rating)

# Price Range Slider

price_range = st.slider(
    "Select Product Price Range",
    min_value=0,
    max_value=20000,
    value=(1000, 10000),
    step=500
)

st.write("Minimum Price:", price_range[0])
st.write("Maximum Price:", price_range[1])

st.checkbox("Show Discounted Products")

# Checkbox Widget

discount_only = st.checkbox(
    "Show Only Discounted Products"
)

if discount_only:
    st.success("Discount filter is enabled!")
else:
    st.info("All products are selected.")
    
    available_only = st.checkbox(
    "Show Available Products",
    value=True
)
    
    st.radio(
    "Select an Option",
    ["Option 1", "Option 2", "Option 3"]
)
    
    # Radio Widget

sort_option = st.radio(
    "Sort Products By",
    [
        "Price: Low to High",
        "Price: High to Low",
        "Highest Rating"
    ],
    horizontal=True
)

st.write("Selected Option:", sort_option)

if sort_option == "Price: Low to High":
    st.success("Products will be sorted by ascending price.")

elif sort_option == "Price: High to Low":
    st.success("Products will be sorted by descending price.")

else:
    st.success("Products will be sorted by highest rating.")
    # Text Input Widget

product_name = st.text_input(
    "Search Product",
    placeholder="Enter product name..."
)

if product_name:
    st.success(f"You searched for: {product_name}")
else:
    st.info("Please enter a product name.")
    
    # Number Input Widget

price = st.number_input(
    "Enter Maximum Product Price",
    min_value=0,
    max_value=100000,
    value=5000,
    step=500
)

st.write("Selected Price:", price)

discount = st.number_input(
    "Enter Discount Percentage",
    min_value=0.0,
    max_value=100.0,
    value=10.0,
    step=0.5
)

st.write("Discount:", discount, "%")

# Form Widget

st.header("Product Information Form")

with st.form("product_form"):

    product_name = st.text_input(
        "Product Name",
        placeholder="Enter product name"
    )

    brand = st.selectbox(
        "Select Brand",
        ["Nike", "Adidas", "Puma", "Samsung"]
    )

    price = st.number_input(
        "Product Price",
        min_value=0,
        value=1000
    )

    rating = st.slider(
        "Product Rating",
        min_value=0.0,
        max_value=5.0,
        value=3.0,
        step=0.5
    )

    submitted = st.form_submit_button(
        "Submit Product"
    )

if submitted:

    if product_name.strip():

        st.success("Product Submitted Successfully!")

        st.write("Product Name:", product_name)
        st.write("Brand:", brand)
        st.write("Price:", price)
        st.write("Rating:", rating)

    else:
        st.warning("Please enter product name.")
        
        # Session State Practice

st.header("Session State Example")

# Initialize Counter
if "count" not in st.session_state:
    st.session_state.count = 0

# Create Columns
col1, col2 = st.columns(2)

# Increase Button
with col1:
    if st.button("Increase Counter"):
        st.session_state.count += 1

# Reset Button
with col2:
    if st.button("Reset Counter"):
        st.session_state.count = 0

# Display Counter
st.metric(
    "Button Click Count",
    st.session_state.count
)

# DataFrame Display

st.header("Product Data Display")

# Sample Product Dataset
products = {
    "Product Name": [
        "Running Shoes",
        "Smartphone",
        "Laptop Bag",
        "Sports T-Shirt"
    ],

    "Brand": [
        "Nike",
        "Samsung",
        "Puma",
        "Adidas"
    ],

    "Price": [
        2999,
        15000,
        999,
        1499
    ],

    "Rating": [
        4.5,
        4.6,
        4.1,
        4.2
    ]
}

df = pd.DataFrame(products)

# Display DataFrame
st.dataframe(
    df,
    width="stretch",
    hide_index=True
)

# Static Table Display

st.subheader("Product Summary")

st.table(df.head(3))


# KPI Metrics

st.header("Product KPI Dashboard")

# Calculate Metrics
total_products = len(df)

average_price = df["Price"].mean()

average_rating = df["Rating"].mean()

highest_rating = df["Rating"].max()

# Create Four Columns
col1, col2, col3, col4 = st.columns(4)

# Display KPI Cards
with col1:
    st.metric(
        "Total Products",
        f"{total_products:,}",
        border=True
    )

with col2:
    st.metric(
        "Average Price",
        f"₹{average_price:,.2f}",
        border=True
    )

with col3:
    st.metric(
        "Average Rating",
        f"{average_rating:.2f}/5",
        border=True
    )

with col4:
    st.metric(
        "Highest Rating",
        f"{highest_rating:.1f}/5",
        border=True
    )

# File Uploader

st.header("Upload Dataset")

uploaded_file = st.file_uploader(
    "Choose a CSV or Excel File",
    type=["csv", "xlsx"]
)

if uploaded_file is not None:

    try:
        # Read CSV or Excel
        if uploaded_file.name.lower().endswith(".csv"):
            df_uploaded = pd.read_csv(uploaded_file)

        else:
            df_uploaded = pd.read_excel(uploaded_file)

        st.success("File Uploaded Successfully!")

        # Display Dataset Information
        st.subheader("Dataset Information")

        col1, col2 = st.columns(2)

        with col1:
            st.metric("Total Rows", len(df_uploaded))

        with col2:
            st.metric("Total Columns", len(df_uploaded.columns))

        # Display Data
        st.subheader("Uploaded Dataset Preview")

        st.dataframe(
            df_uploaded,
            use_container_width=True
        )

    except Exception as e:
        st.error(f"Error reading file: {e}")

else:
    st.info("Please upload a CSV or Excel file.")

# CSV Download

st.header("Download Product Data")

csv_data = df.to_csv(index=False).encode("utf-8-sig")

st.download_button(
    label="Download CSV",
    data=csv_data,
    file_name="flipkart_products.csv",
    mime="text/csv"
)

# Excel Download

excel_buffer = BytesIO()

with pd.ExcelWriter(
    excel_buffer,
    engine="openpyxl"
) as writer:

    df.to_excel(
        writer,
        index=False,
        sheet_name="Products"
    )

st.download_button(
    label="Download Excel",
    data=excel_buffer.getvalue(),
    file_name="flipkart_products.xlsx",
    mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
)

# Bar Chart

st.header("Brand-wise Product Analysis")

# Sample Practice Data
# Illustrative data, not actual Flipkart records

chart_df = pd.DataFrame({
    "Brand": [
        "Nike",
        "Adidas",
        "Puma",
        "Samsung",
        "Nike",
        "Samsung"
    ]
})

# Calculate Brand-wise Product Count
brand_counts = chart_df["Brand"].value_counts()

# Display Bar Chart
st.subheader("Total Products by Brand")

st.bar_chart(
    brand_counts,
    x_label="Brand",
    y_label="Total Products",
    color="#FF8C42"
)
