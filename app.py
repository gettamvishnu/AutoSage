import streamlit as st
from PIL import Image
import os
from dotenv import load_dotenv
from google import genai

# ---------------------------------
# Load API Key
# ---------------------------------
load_dotenv()

api_key = os.getenv("GOOGLE_API_KEY")

if not api_key:
    st.error("❌ GOOGLE_API_KEY not found in .env file")
    st.stop()

client = genai.Client(api_key=api_key)

# ---------------------------------
# Prompt
# ---------------------------------
PROMPT = """
You are an automobile expert.

Analyze the vehicle in the image and provide:

Brand:
Model:
Vehicle Type:
Fuel Type:
Mileage:
Key Features:
Approx Price in INR:
Maintenance Cost:
Unique Selling Points:
"""

# ---------------------------------
# Streamlit UI
# ---------------------------------
st.set_page_config(page_title="AutoSage", page_icon="🚗")

st.title("🚗 AutoSage — AI Vehicle Analyzer")

uploaded_file = st.file_uploader(
    "Upload vehicle image",
    type=["jpg", "jpeg", "png"]
)

if uploaded_file is not None:

    image = Image.open(uploaded_file)

    st.image(image, caption="Uploaded Vehicle", width="stretch")

    if st.button("Analyze Vehicle"):

        with st.spinner("Analyzing..."):

            try:
                response = client.models.generate_content(
                    model="gemini-2.0-flash",
                    contents=[PROMPT, image]
                )

                st.success("Analysis Complete ✅")
                st.write(response.text)

            except Exception as e:
                st.error(f"Error: {e}")

else:
    st.info("Upload an image to begin.")