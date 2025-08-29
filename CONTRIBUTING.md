# Contributing to AskAI

Thank you for considering contributing to **AskAI** 🎉  
Your ideas, fixes, and improvements help make this project better for everyone.  

---

## 🛠 How You Can Contribute
- **Report Bugs** → Open an [issue](../../issues) with steps to reproduce.  
- **Suggest Features** → Share new ideas and improvements.  
- **Improve Code** → Optimize performance, fix bugs, or add new functionality.  
- **Documentation** → Improve README, add examples, or write tutorials.  

---

## ⚙️ Development Setup
1. Fork the repository and clone your fork:
   ```bash
   git clone https://github.com/<your-username>/AskAI.git
   cd AskAI

2. Create a virtual environment:

    python -m venv venv
    source venv/bin/activate   # Linux/Mac
    venv\Scripts\activate      # Windows


3. Install dependencies:

    pip install -r requirements.txt


4. Create a .env file based on .env.example and add your API key(s).

5. Run the app:

    streamlit run app.py

## 📏 Code Guidelines

- Follow PEP8 (Python style guide).

- Write clear commit messages (e.g., fix: bug in response parser).

- Keep functions modular and readable.

- Add comments for non-trivial code.

## 🔀 Pull Request Process

1. Create a feature branch:

    git checkout -b feature-name


2. Commit your changes:

    git commit -m "feat: add new feature"


3. Push your branch:

    git push origin feature-name


4. Open a Pull Request (PR) → describe what you changed and why.