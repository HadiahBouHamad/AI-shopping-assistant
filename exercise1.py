from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.tools import tool
from langchain_classic.agents import create_tool_calling_agent, AgentExecutor
from langchain_community.tools.tavily_search import TavilySearchResults
from langchain_classic.memory import ConversationBufferMemory
import requests


load_dotenv()
BASE_URL = "https://dummyjson.com"


@tool
def search_products(query: str) -> list[dict]:
    """Search for products by using the whole query string as the search term. Return a list of products with their title, price, image, and a link to the product page."""
    response = requests.get(f"{BASE_URL}/products")
    response.raise_for_status()
    # print(response.json())
    words = query.lower().split()

    return [
        {
            "id": p["id"],
            "title": p["title"],
            "price": p["price"],
            "image": p["thumbnail"],
            "url": f"{BASE_URL}/products/{p['id']}",
        }
        for p in response.json().get("products", [])
        if any(
            w in (p["title"] + " " + p["category"] + " " + p["description"]).lower()
            for w in words
        )
    ]

@tool
def get_product_reviews(product_id: int) -> list[dict]:
    """Get reviews for a product by its ID. Return a list of reviews with their rating and text."""
    response = requests.get(f"{BASE_URL}/products/{product_id}")
    response.raise_for_status()
    return [
        {
            "rating": r["rating"],
            "comment": r["comment"],
        }
        for r in response.json().get("reviews", [])
    ]

tools =[search_products, get_product_reviews]

prompt = ChatPromptTemplate.from_messages(
    [
        ("system", "You are a shopping assistant for a store. "
        "ALWAYS use the search_products tool to find products before answering. "
        "Only recommend products returned by the tool. "
        "Search with the whole user query as the search term. "
        "Check the price and gender the user is asking about before recommending the product."
        "remember to return the product title, price, image and a link to the product page. add a style to the product cards to make them look nice. "
        "If the user asks about reviews or what people think of a product, call "
        "get_product_reviews once with its id, then summarize the comments in 2-3 "
        "sentences and mention the average rating. Never invent reviews. "),
        ("placeholder", "{chat_history}"),
        ("human", "{input}"),
        ("placeholder", "{agent_scratchpad}")
    ]
)

llm = ChatGoogleGenerativeAI(
    model = "gemini-3.5-flash-lite"
)

memory = ConversationBufferMemory (
    memory_key = "chat_history",
    return_messages = True,
    input_key="input",
    output_key="output",
    )

agent = create_tool_calling_agent(llm, tools, prompt)

agent_executor = AgentExecutor(
    agent = agent,
    tools = tools,
    memory =  memory,
    verbose = True
)

def chat_with_agent(message, history):
    response = agent_executor.invoke({"input": message})
    return response["output"]

if __name__ == "__main__":
    import gradio as gr

    iface = gr.ChatInterface(
        fn=chat_with_agent,
        title="AI Shopping Assistant",
        description="Ask me to find products for you!")

    iface.launch()