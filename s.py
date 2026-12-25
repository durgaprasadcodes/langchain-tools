import ast
from time import perf_counter
from langchain_community.tools import YouTubeSearchTool

st = perf_counter()
# Initialize the tool
youtube_tool = YouTubeSearchTool()

# Search YouTube
result = youtube_tool.invoke({"query": "LangGraph tutorial,5"})

urls = ast.literal_eval(result)

for url in urls:
    print(url)

print(st - perf_counter())
