import streamlit as st
import os
import google.generativeai as genai
from PIL import Image

# Load the API key from a .env file or Streamlit secrets
# For local development, you can use a .env file
# genai.configure(api_key=os.environ["GOOGLE_API_KEY"])

# For deployment on Streamlit Cloud, use secrets
genai.configure(api_key=st.secrets["GOOGLE_API_KEY"])

# Function to load Gemini-Pro-Vision model and get a response
def get_gemini_response(input, image):
    model = genai.GenerativeModel('gemini-pro-vision')
    if input:
        response = model.generate_content([input, image])
    else:
        response = model.generate_content(image)
    return response.text

# Set up the Streamlit app
st.set_page_config(page_title="Gemini VLM Application")
st.header("Vision Language Model with Gemini")
input_prompt = st.text_input("Input Prompt:", key="input")
uploaded_file = st.file_uploader("Choose an image...", type=["jpg", "jpeg", "png"])
image = ""
if uploaded_file is not None:
    image = Image.open(uploaded_file)
    st.image(image, caption="Uploaded Image.", use_column_width=True)

submit_button = st.button("Analyze the Image")

# If the "Analyze" button is clicked
if submit_button:
    if uploaded_file is None:
        st.warning("Please upload an image first.")
    else:
        with st.spinner('Analyzing...'):
            response = get_gemini_response(input_prompt, image)
            st.subheader("The AI's Response:")
            st.write(response)
