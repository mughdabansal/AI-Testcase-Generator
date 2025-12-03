# 🧪 AI-Driven Test Case Generator

An intelligent tool that leverages **Google Gemini AI** to automatically generate comprehensive `pytest` unit tests for your Python code. Built with **Streamlit** for a seamless user experience.

## 🚀 Features

- **AI-Powered Generation**: Uses Google's Gemini models (Free Tier supported) to understand code logic and generate relevant tests.
- **Interactive UI**: Simple and clean web interface built with Streamlit.
- **Local Repo Integration**: Browse and load Python files directly from your local projects.
- **Instant Feedback**: View generated tests instantly and download them as `.py` files.
- **Cost-Free**: Designed to work with the free tier of Google Gemini API.

## 🛠️ Tech Stack

- **Language**: Python
- **Frontend**: Streamlit
- **AI Provider**: Google Generative AI (Gemini)
- **Testing Framework**: Pytest

## 📦 Installation

1.  **Clone the repository**:
    ```bash
    git clone https://github.com/yourusername/ai-test-generator.git
    cd ai-test-generator
    ```

2.  **Install dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

3.  **Set up API Key**:
    - Get your free API key from [Google AI Studio](https://aistudio.google.com/).
    - Create a `.env` file in the `src` folder and add:
      ```
      GEMINI_API_KEY=your_api_key_here
      ```
    - *Alternatively, you can enter the key in the app sidebar.*

## 🏃‍♂️ Usage

Run the application:
```bash
cd src
streamlit run app.py
```

1.  **Select Input**: Paste code manually or choose "Local Repository" to load a file.
2.  **Generate**: Click the "Generate Tests" button.
3.  **Review**: Copy the generated code or download the file.

## 🤝 Contributing

Contributions are welcome! Feel free to open issues or submit pull requests.

## 📄 License

This project is open-source and available under the MIT License.
