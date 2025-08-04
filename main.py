# main.py

import os
import streamlit as st
from PIL import Image as PILImage
from agno.agent import Agent
from agno.models.google import Gemini
from agno.tools.duckduckgo import DuckDuckGoTools
from agno.media import Image as AgnoImage

from utils.storage import save_image
from utils.pdf_tools import save_analysis_to_pdf
from utils.chat_history import init_chat_history, display_chat_history, add_to_history, reset_history

# ----------- API Key Configuration -----------
if "GOOGLE_API_KEY" not in st.session_state:
    st.session_state.GOOGLE_API_KEY = None

init_chat_history()

with st.sidebar:
    st.title("ℹ️ Configuration")
    if not st.session_state.GOOGLE_API_KEY:
        api_key = st.text_input("Enter your Google API Key:", type="password")
        st.caption("Get your API key from [Google AI Studio](https://aistudio.google.com/apikey) 🔑")
        if api_key:
            st.session_state.GOOGLE_API_KEY = api_key
            st.success("API Key saved!")
            st.rerun()
    else:
        st.success("API Key is configured")
        if st.button("🔄 Reset API Key"):
            st.session_state.GOOGLE_API_KEY = None
            st.rerun()

    model_option = st.selectbox("🔁 Choose Model", ["Gemini Flash", "Gemini Pro"])
    model_id = "gemini-2.0-flash" if model_option == "Gemini Flash" else "gemini-pro-vision"

    st.info("This tool provides AI-powered analysis of medical imaging data using advanced computer vision and radiological expertise.")
    st.warning("⚠ DISCLAIMER: This tool is for educational and informational purposes only.")

# ----------- AI Agent Setup -----------
medical_agent = Agent(
    model=Gemini(id=model_id, api_key=st.session_state.GOOGLE_API_KEY),
    tools=[DuckDuckGoTools()],
    markdown=True
) if st.session_state.GOOGLE_API_KEY else None

if not medical_agent:
    st.warning("Please configure your API key in the sidebar to continue")

# ----------- Prompt for Diagnosis -----------
query = """
You are a highly skilled medical imaging expert. Analyze the patient's image and structure your response:
1. Image Type & Region
2. Key Findings
3. Diagnostic Assessment
4. Patient-Friendly Explanation
5. Research Context (use DuckDuckGo)
"""

# ----------- Main Interface -----------
st.title("🏥 Medical Imaging Diagnosis Agent")
st.write("Upload a medical image for professional analysis")

uploaded_file = st.file_uploader("Upload Medical Image", type=["jpg", "jpeg", "png", "dicom"])

if uploaded_file:
    image = PILImage.open(uploaded_file)
    resized_image = image.resize((500, int(500 * image.size[1] / image.size[0])))
    st.image(resized_image, caption="📷 Uploaded Medical Image", use_container_width=True)

    if st.button("🔍 Analyze Image", type="primary"):
        with st.spinner("Analyzing image..."):
            try:
                image_path = save_image(resized_image, uploaded_file.name)
                agno_image = AgnoImage(filepath=image_path)
                response = medical_agent.run(query, images=[agno_image])
                answer = response.content

                add_to_history(uploaded_file.name, answer)
                pdf_path = save_analysis_to_pdf(uploaded_file.name, answer)

                st.success("✅ Analysis completed!")
                st.download_button("⬇️ Download PDF Report", open(pdf_path, "rb"), file_name="report.pdf")

            except Exception as e:
                st.error(f"❌ Error: {e}")

# ----------- Chat History -----------
display_chat_history()
if st.button("🗑️ Clear Chat History"):
    reset_history()
    st.rerun()

