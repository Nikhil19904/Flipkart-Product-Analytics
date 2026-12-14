import mysql.connector
import streamlit as st


def get_connection(username, password):
    try:
        connection = mysql.connector.connect(
            host="localhost",
            port=3306,
            user=username,
            password=password,
            database="flipkart_analytics"
        )

        return connection

    except mysql.connector.Error as e:
        st.error(f"MySQL connection failed: {e}")
        return None