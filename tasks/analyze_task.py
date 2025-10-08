from crewai import Task
from agents.analyst_agent import analyst_agent

get_stock_analysis = Task(
    description=(
        "Analyze the recent performance of the stock: {stock}. Use live market data tools to collect "
        "information such as the current price, daily percentage change, trading volume, and other relevant metrics. "
        "Summarize how the stock is performing today and highlight any notable patterns or insights derived from the data."
    ),
    expected_output=(
        "Provide a concise, bullet-point summary including:\n"
        "- Current stock price\n"
        "- Daily price change and percentage\n"
        "- Trading volume and volatility\n"
        "- Key trends or immediate observations"
    ),
    agent=analyst_agent
)
