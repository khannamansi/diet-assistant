# 🥗 Smart Diet Assistant

An AI-powered diet and recipe assistant built with LangChain and OpenAI GPT-4o-mini. Input your diet goals and current fridge ingredients to get personalized recipe ideas and a weekly shopping list — all in a clean, interactive UI.

## 🚀 Live Demo

(https://diet-assistant.streamlit.app/)

## ✨ Features

- 🍳 **Recipe Generator** — Get 2-3 personalized recipes based on your fridge ingredients, calorie targets, and protein goals
- 🛒 **Smart Shopping List** — Generate a categorized weekly staples list tailored to your diet goals and what you already have
- ⚙️ **Customizable Goals** — Set daily calorie targets, protein goals, and dietary restrictions
- ⚡ **Fast & Lightweight** — Powered by GPT-4o-mini for quick, cost-efficient responses

## 🛠️ Tech Stack

| Layer | Technology |
|-------|-----------|
| LLM Orchestration | LangChain, LangChain-OpenAI |
| Language Model | OpenAI GPT-4o-mini |
| UI | Streamlit |
| Language | Python 3.10+ |
| Config | python-dotenv |

## 📁 Project Structure

```
diet-assistant/
├── app.py              # Main Streamlit application
├── .env                # Environment variables (not committed)
├── requirements.txt    # Project dependencies
└── README.md           # Project documentation
```

## ⚙️ Getting Started

### Prerequisites
- Python 3.10+
- OpenAI API key ([get one here](https://platform.openai.com))

### Installation

```bash
# Clone the repository
git clone https://github.com/khannamansi/diet-assistant.git
cd diet-assistant

# Create and activate virtual environment
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### Environment Setup

Create a `.env` file in the root directory:

```bash
OPENAI_API_KEY=your_openai_api_key_here
```

### Run the App

```bash
streamlit run app.py
```

The app will open automatically in your browser at `http://localhost:8501`

## 📖 How to Use

1. **Set your goals** in the sidebar — daily calories, protein target, and any dietary restrictions
2. **List your ingredients** — add what's currently in your fridge
3. Click **🍳 Get Recipe Ideas** — get 2-3 personalized recipes with calories, protein, and instructions
4. Click **🛒 Get Shopping List** — get a categorized weekly staples list to always have on hand

## 🔮 Future Improvements

- [ ] RAG pipeline with ChromaDB vector store for a curated recipe knowledge base
- [ ] User profiles and meal history persistence
- [ ] Daily meal plan generation across breakfast, lunch, and dinner
- [ ] Macro tracking and nutritional breakdown charts
- [ ] Ingredient substitution suggestions
- [ ] Multi-user support with authentication

## 👩‍💻 Author

**Mansi Khanna**
- LinkedIn: [linkedin.com/in/mansikhanna23](https://linkedin.com/in/mansikhanna23)
- GitHub: [github.com/khannamansi](https://github.com/khannamansi)

## 📄 License

MIT License — feel free to use and modify.
```
