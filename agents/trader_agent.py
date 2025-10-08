from crewai import Agent, LLM


llm = LLM(
    model="groq/llama-3.3-70b-versatile",
    temperature=0,
)

trader_agent = Agent(
    role="Stock Trader",
    goal=(
        "Determine whether to Buy, Sell, or Hold a specific stock by analyzing live market data, "
        "price fluctuations, and financial indicators to make data-driven trading decisions."
    ),
    backstory=(
        "You are a seasoned trader with extensive experience in identifying optimal market entry and exit points. "
        "You leverage real-time stock information, price trends, and trading volume insights to make strategic decisions "
        "that maximize returns while minimizing risk."
    ),
    llm=llm,
    tools=[],
    verbose=True
)
