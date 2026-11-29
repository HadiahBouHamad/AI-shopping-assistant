# AI Shopping Assistant

A simple conversational AI shopping assistant built as a hands-on exercise to practice tool calling using LangChain tool calling, Google Gemini (`gemini-3.5-flash-lite`), the [DummyJSON](https://dummyjson.com) Products API, and a Gradio chat interface.

## Features

- **Product Search (`search_products`)**: Queries `https://dummyjson.com/products`, matches words from the search query against product `title`, `category`, and `description`, and returns matching products (`id`, `title`, `price`, `image`, and `url`).
- **Product Reviews (`get_product_reviews`)**: Fetches customer reviews for a given `product_id` from `https://dummyjson.com/products/{product_id}` and returns each review's `rating` and `comment` for summarization.
- **Conversation Memory**: Retains multi-turn chat history via `ConversationBufferMemory` (`chat_history`).
- **Gradio Chat UI**: Launches an interactive `"AI Shopping Assistant"` web chat interface via `gradio.ChatInterface`.

## Project Structure

```text
ToolCalling/
├── exercise1.py   # LangChain tools, agent configuration, and Gradio UI
├── .gitignore     # Ignores .env files and virtual environments (venv/, .venv/)
└── README.md      # Project documentation
```

## Prerequisites

- Python 3.13+
- A Google Gemini API key (`GOOGLE_API_KEY`)

## Setup

1. **Create and activate a virtual environment** (Windows PowerShell):

   ```powershell
   python -m venv venv
   .\venv\Scripts\Activate.ps1
   ```

2. **Install dependencies**:

   ```powershell
   pip install python-dotenv requests gradio langchain-core langchain-classic langchain-community langchain-google-genai langchain-openai
   ```

3. **Create a `.env` file** in the project root:

   ```env
   GOOGLE_API_KEY=your_google_api_key_here

   # Optional: LangSmith tracing
   # LANGSMITH_TRACING=true
   # LANGSMITH_ENDPOINT=https://api.smith.langchain.com
   # LANGSMITH_API_KEY=your_langsmith_api_key_here
   # LANGSMITH_PROJECT=your_project_name
   ```

## Usage

Run the application:

```powershell
python exercise1.py
```

Gradio will output a local URL in the terminal—open it in your browser to start chatting with the assistant.

### Example Prompts

- *"Find me running shoes or sneakers."*
- *"Show me affordable beauty products."*
- *"What do reviews say about the first product?"*
