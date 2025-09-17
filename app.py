import streamlit as st
import os
import google.generativeai as genai
from PIL import Image

# --- Set Page Config (Must be the very first Streamlit command) ---
st.set_page_config(
    page_title="Gemini Vision App",
    page_icon="🤖",
    layout="wide"
)

# Use st.secrets for Streamlit Cloud deployment
# or load from environment variable for local development
if "GEMINI_API_KEY" in st.secrets:
    GEMINI_API_KEY = st.secrets["GEMINI_API_KEY"]
else:
    GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY")

if not GEMINI_API_KEY:
    st.error("GEMINI_API_KEY is not set. Please add it to your Streamlit secrets or environment variables.")
    st.stop()

# Configure the Google Generative AI API
genai.configure(api_key=GEMINI_API_KEY)

# Initialize the Gemini Pro Vision model
model = genai.GenerativeModel('gemini-pro-vision')

def get_gemini_response(input_text, uploaded_image):
    """
    Generates a response from the Gemini Pro Vision model.
    """
    if input_text and uploaded_image:
        response = model.generate_content([input_text, uploaded_image])
    elif uploaded_image:
        response = model.generate_content(uploaded_image)
    else:
        return "Please upload an image or provide a prompt."

    return response.text

# --- Main Streamlit UI ---
st.title("Gemini Vision App")
st.markdown("This app uses the Gemini Pro Vision model to answer questions about images.")

# User input sections
uploaded_file = st.file_uploader("Choose an image...", type=["jpg", "jpeg", "png"])
user_prompt = st.text_input("Ask a question about the image:")

image = None
if uploaded_file is not None:
    image = Image.open(uploaded_file)
    st.image(image, caption='Uploaded Image', use_column_width=True)

# Generate response on button click
if st.button("Get Response"):
    if uploaded_file is not None or user_prompt:
        with st.spinner("Generating response..."):
            response = get_gemini_response(user_prompt, image)
            st.markdown("---")
            st.subheader("Gemini's Response:")
            st.write(response)
    else:
        st.warning("Please upload an image or enter a question.")
