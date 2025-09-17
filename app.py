import streamlit as st
from together import Together
import base64

st.title("Together AI VLM Agent")

# Access the Together AI API key from Streamlit secrets
try:
    together_api_key = st.secrets["TOGETHER_API_KEY"]
except KeyError:
    st.error("TOGETHER_API_KEY not found in Streamlit secrets. Please set it in .streamlit/secrets.toml")
    st.stop()

# Initialize the Together AI client
client = Together(api_key=together_api_key)

# User input
uploaded_file = st.file_uploader("Upload an image...", type=["jpg", "jpeg", "png"])
user_query = st.text_input("Enter your question about the image:")

if uploaded_file and user_query:
    st.image(uploaded_file, caption="Uploaded Image", use_column_width=True)
    
    # Encode the image to base64 for the API call
    image_bytes = uploaded_file.read()
    base64_image = base64.b64encode(image_bytes).decode('utf-8')
    
    with st.spinner("Analyzing image..."):
        try:
            # Together AI's API for multi-modal input
            response = client.chat.completions.create(
                model="meta-llama/Llama-3.2-11B-Vision-Instruct-Turbo", # Example VLM model
                messages=[
                    {
                        "role": "user",
                        "content": [
                            {
                                "type": "text",
                                "text": user_query
                            },
                            {
                                "type": "image_url",
                                "image_url": {
                                    "url": f"data:image/jpeg;base64,{base64_image}"
                                }
                            }
                        ]
                    }
                ]
            )
            
            st.success("Analysis complete!")
            st.subheader("Response:")
            st.write(response.choices[0].message.content)
            
        except Exception as e:
            st.error(f"An error occurred: {e}")
