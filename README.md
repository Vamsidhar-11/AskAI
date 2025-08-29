# AskAI – A Simple GenAI Assistant

AskAI is a lightweight Generative AI web app built with **Streamlit** and **LangChain**, powered by **Ollama LLMs**.  
It allows users to ask natural language questions and receive intelligent AI-generated responses in real time.

---

## 🚀 Features
- Simple, interactive **Streamlit UI**
- Powered by **LangChain Expression Language (LCEL)**
- Uses **Ollama** models locally (example: `gemma3:1b`)
- Environment variable management with `.env`
- Clean modular pipeline using prompt templates + output parser

---

## 📦 Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/Vamsidhar-11/AskAI.git
   cd AskAI

2. Create and activate a virtual environment:

    python -m venv venv
    source venv/bin/activate   # Linux/Mac
    venv\Scripts\activate      # Windows


3. Install dependencies:

    pip install -r requirements.txt


4. Create a .env file in the root directory and add:

    LANGCHAIN_API_KEY=your_langchain_api_key_here

▶️ Usage

Run the Streamlit app:

streamlit run app.py


Go to localhost in your browser.
Type your question, and let MindBridge AI generate an answer.

📚 Tech Stack

Python 3.10+

Streamlit

LangChain

Ollama LLMs

dotenv