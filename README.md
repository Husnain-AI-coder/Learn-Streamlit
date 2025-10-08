

# 🤖 Smart Chat Assistant

A beginner-friendly Streamlit project that demonstrates building an interactive chat application powered by OpenAI's GPT-4o-mini model. This project includes both a learning component (exploring Streamlit basics) and a fully functional AI chat assistant.

## 📋 Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Project Structure](#project-structure)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Configuration](#configuration)
- [Usage](#usage)
- [Learning Resources](#learning-resources)
- [Technologies Used](#technologies-used)

## 🎯 Overview

This project serves two main purposes:

1. **Learning Streamlit Components** (`streamlit_components.py`) - A comprehensive exploration of Streamlit's basic features and components
2. **Smart Chat Assistant** (`app.py`) - A practical implementation of an AI-powered chat interface using GPT-4o-mini

## ✨ Features

### Smart Chat Assistant (app.py)
- 💬 Real-time conversation with GPT-4o-mini
- 🎨 Clean and modern user interface
- 🎛️ Adjustable creativity level (temperature control)
- 💾 Chat history persistence during session
- 🗑️ Clear chat functionality
- 📱 Responsive wide layout

### Streamlit Components Demo (streamlit_components.py)
- Text elements (titles, headers, markdown)
- User input widgets (text input, number input, selectbox)
- Data visualization (dataframes, charts)
- File uploading
- Sidebar navigation
- Status messages (success, warning, error, info)
- Session state management
- Custom styling with HTML/CSS

## 📁 Project Structure

```
learn-streamlit/
│
├── app.py                      # Main chat application
├── streamlit_components.py     # Streamlit basics learning file
├── pyproject.toml             # Project dependencies
├── .gitignore                 # Git ignore rules
├── .env                       # Environment variables (not tracked)
└── README.md                  # Project documentation
```

## 🔧 Prerequisites

- Python 3.12 or higher
- [uv](https://github.com/astral-sh/uv) package manager (recommended) or pip
- OpenAI API key
- Basic understanding of Python

## 🚀 Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/Husnain-AI-coder/Learn-Streamlit.git
   cd learn-streamlit
   ```

2. **Create a virtual environment** (optional but recommended)

   **Using uv:**
   ```bash
   uv venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```
   
   **Using pip:**
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```

3. **Install dependencies**

   **Using uv (recommended - faster):**
   ```bash
   uv sync
   ```
   
   **Using pip:**
   ```bash
   pip install -e .
   ```
   
   Or install packages individually:
   ```bash
   pip install streamlit openai python-dotenv
   ```

## ⚙️ Configuration

1. **Create a `.env` file** in the project root directory

2. **Add your OpenAI API key:**
   ```
   OPENAI_API_KEY=your_api_key_here
   ```

3. **Get an OpenAI API key:**
   - Visit [OpenAI Platform](https://platform.openai.com/)
   - Sign up or log in
   - Navigate to API keys section
   - Create a new API key

## 💻 Usage

### Running the Chat Assistant

```bash
streamlit run app.py
```

The application will open in your default browser at `http://localhost:8501`

**Using the Chat Assistant:**
1. Type your message in the chat input box at the bottom
2. Press Enter or click the send button
3. Adjust the creativity level (temperature) in the sidebar (0.0 = precise, 1.0 = creative)
4. Click "Clear chat" in the sidebar to reset the conversation

### Running the Streamlit Components Demo

```bash
streamlit run streamlit_components.py
```

Explore various Streamlit components including:
- Text input and display
- Number inputs and calculations
- Data tables and charts
- File uploaders
- Session state counters
- Custom styling examples

## 📚 Learning Resources

This project is designed for learning purposes. Key concepts covered:

- **Streamlit Basics:** Layout, widgets, and interactivity
- **API Integration:** Connecting to OpenAI's API
- **State Management:** Using `st.session_state` for chat history
- **Environment Variables:** Secure API key management with `python-dotenv`
- **UI/UX Design:** Creating an attractive and functional interface

## 🛠️ Technologies Used

- **[uv](https://github.com/astral-sh/uv)** - Fast Python package installer and resolver
- **[Streamlit](https://streamlit.io/)** (v1.50.0+) - Web framework for data apps
- **[OpenAI API](https://openai.com/)** (v2.2.0+) - GPT-4o-mini model
- **[Python-dotenv](https://pypi.org/project/python-dotenv/)** (v1.1.1+) - Environment variable management
- **Python** (v3.12+)

## 🤝 Contributing

This is a learning project, but suggestions and improvements are welcome! Feel free to:
- Report bugs
- Suggest new features
- Submit pull requests

## 📝 License

This project is open source and available for educational purposes.

## 🙏 Acknowledgments

- Built with [Streamlit](https://streamlit.io/)
- Powered by [OpenAI GPT-4o-mini](https://openai.com/)
- Created as a learning project to understand Streamlit framework

---

**Note:** Remember to never commit your `.env` file or expose your API keys publicly. Always use environment variables for sensitive information.