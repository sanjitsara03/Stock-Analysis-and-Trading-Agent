from crewai import Task
from agents.trader_agent import trader_agent


trade_decision = Task(
    description=(
        "Utilize real-time market data and stock performance metrics for {stock} to form a strategic trading decision. "
        "Evaluate critical indicators such as the current price, daily percentage change, trading volume, and recent momentum. "
        "Based on this assessment, provide a clear recommendation on whether to **Buy**, **Sell**, or **Hold** the stock."
    ),
    expected_output=(
        "Deliver a confident and well-supported trading recommendation (Buy / Sell / Hold), including:\n"
        "- Current stock price and daily change\n"
        "- Trading volume and market activity insights\n"
        "- Justification for the decision using technical indicators or risk–reward rationale"
    ),
    agent=trader_agent
)
