import streamlit as st
from prompts import TEST_GENERATION_PROMPT
from llm_client import GeminiClient
import os
import glob

st.set_page_config(page_title="AI Test Generator", page_icon="🧪", layout="wide")

st.title("🧪 AI-Driven Test Case Generator")
st.markdown("Generate **Pytest** unit tests instantly using Google Gemini (Free).")

# Sidebar for API Key & Mode
with st.sidebar:
    st.header("Configuration")
    api_key = st.text_input("Enter Gemini API Key", type="password", help="Get your free key from aistudio.google.com")
    st.info("Your key is not stored permanently.")
    
    st.markdown("---")
    st.header("Input Method")
    input_mode = st.radio("Choose source:", ["Paste Code", "Local Repository"])

# Main Input Area
col1, col2 = st.columns(2)

with col1:
    st.subheader("Input Source Code")
    
    source_code = ""
    
    if input_mode == "Local Repository":
        repo_path = st.text_input("Enter local repository path:", placeholder="C:/Users/Name/Projects/MyRepo")
        if repo_path and os.path.exists(repo_path):
            # Find all python files recursively
            files = glob.glob(os.path.join(repo_path, "**", "*.py"), recursive=True)
            if files:
                selected_file = st.selectbox("Select a file:", files)
                if selected_file:
                    with open(selected_file, "r", encoding="utf-8") as f:
                        source_code = f.read()
                    st.success(f"Loaded: {os.path.basename(selected_file)}")
            else:
                st.warning("No .py files found in this directory.")
        elif repo_path:
            st.error("Invalid path. Please check the directory path.")
            
    # Text area is populated by file read or empty for manual paste
    source_code = st.text_area("Source Code:", value=source_code, height=500, placeholder="def add(a, b):\n    return a + b")
    
    generate_btn = st.button("Generate Tests 🚀", type="primary")

with col2:
    st.subheader("Generated Test Cases")
    if generate_btn:
        if not api_key:
            st.error("Please enter your Gemini API Key in the sidebar first!")
        elif not source_code.strip():
            st.warning("Please paste some source code to test.")
        else:
            with st.spinner("Analyzing code and generating tests..."):
                try:
                    client = GeminiClient(api_key=api_key)
                    st.info(f"Using model: {client.model.model_name}") # Debug info
                    prompt = TEST_GENERATION_PROMPT.format(code=source_code)
                    generated_code = client.generate_tests(prompt)
                    
                    # Clean up markdown if present
                    clean_code = generated_code.replace("```python", "").replace("```", "").strip()
                    
                    st.code(clean_code, language="python")
                    st.success("Tests generated successfully!")
                    
                    st.download_button(
                        label="Download test_generated.py",
                        data=clean_code,
                        file_name="test_generated.py",
                        mime="text/x-python"
                    )
                except Exception as e:
                    st.error(f"An error occurred: {str(e)}")

st.markdown("---")
st.markdown("Built with ❤️ using Streamlit & Gemini")
