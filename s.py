from dotenv import load_dotenv
from langchain_tavily import TavilyExtract

load_dotenv()

extract_tool = TavilyExtract(extract_depth="advanced")

result = extract_tool.invoke({"urls": ["https://durgaprasadcodes.vercel.app"]})

print(result)
