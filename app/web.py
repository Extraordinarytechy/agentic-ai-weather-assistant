import streamlit as st
from app.core import (
    generate_points_url,
    execute_curl,
    extract_forecast_url,
    summarize_weather
)

st.set_page_config(page_title="Agentic Weather Assistant")

st.title("Agentic AI Weather Assistant")
st.write("Powered by Amazon Bedrock (Claude 4.5 Sonnet)")

location = st.text_input("Enter location:")

if st.button("Get Forecast"):

    if not location:
        st.error("Enter a valid location")
        st.stop()

    success, points_url = generate_points_url(location)
    if not success:
        st.error(points_url)
        st.stop()

    success, points_response = execute_curl(points_url)
    if not success:
        st.error(points_response)
        st.stop()

    success, forecast_url = extract_forecast_url(points_response)
    if not success:
        st.error(forecast_url)
        st.stop()

    success, forecast_data = execute_curl(forecast_url)
    if not success:
        st.error(forecast_data)
        st.stop()

    success, summary = summarize_weather(forecast_data, location)
    if not success:
        st.error(summary)
        st.stop()

    st.subheader("Forecast")
    st.write(summary)
