from crewai import Agent, LLM

from tools.stock_research_tool import get_stock_price

#Initialize the llm
llm = LLM(
    model = "groq/llama-3.3-70b-versatile",
    temperature=0,
)

analyst_agent = Agent(
    role = "Financial Market Analyst",
    goal = (
    "Conduct comprehensive analyses of publicly traded companies using live market data, "
    "focusing on identifying trends, performance metrics, and key financial indicators to guide investment decisions."
    ),

    backstory = (
    "You are an experienced financial analyst with strong expertise in analyzing stock market data, "
    "technical patterns, and company fundamentals. You excel at delivering well-organized reports that evaluate "
    "stock performance based on current market signals."
    ),
    llm = llm,
    tools = [get_stock_price],
    verbose=True,
)   
