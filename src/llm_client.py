import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

class GeminiClient:
    def __init__(self, api_key=None):
        self.api_key = api_key or os.getenv("GEMINI_API_KEY")
        if not self.api_key:
            raise ValueError("Gemini API Key is missing. Please provide it in the UI or .env file.")
        
        genai.configure(api_key=self.api_key)
        # Using gemini-2.5-flash as it is a stable model with better quotas
        self.model = genai.GenerativeModel('gemini-2.5-flash')

    def generate_tests(self, prompt):
        try:
            response = self.model.generate_content(prompt)
            return response.text
        except Exception as e:
            return f"Error generating tests: {str(e)}"
