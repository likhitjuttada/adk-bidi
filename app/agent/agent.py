"""Google Search Agent definition for ADK Bidi-streaming demo."""

import os
import sys
from pathlib import Path
from dotenv import load_dotenv

# Load .env early so DEMO_AGENT_MODEL is available at import time
load_dotenv(Path(__file__).parent.parent / ".env")

from google.adk.agents import Agent
from google.adk.tools import google_search
from google.adk.tools.mcp_tool import McpToolset
from google.adk.tools.mcp_tool.mcp_session_manager import StdioConnectionParams
from mcp import StdioServerParameters

DEMO_AGENT_MODEL = os.getenv("DEMO_AGENT_MODEL", "gemini-2.0-flash")  # gemini-2.0-flash supports google_search + sub_agents
NOTION_TOKEN=os.getenv("NOTION_TOKEN")

# On Windows, npx is a .cmd script — subprocess can't find bare "npx"
# NPX_CMD = "npx.cmd" if sys.platform == "win32" else "npx"

# notion_mcp = McpToolset(
#             connection_params=StdioConnectionParams(
#                 server_params=StdioServerParameters(
#                     command="npx",
#                     args=[
#                         "-y",
#                         "@notionhq/notion-mcp-server@1.6.0",
#                     ],
#                     env={
#                         "PATH": os.environ["PATH"],
#                         "NOTION_TOKEN": NOTION_TOKEN,
#                     }
#                 ),
#                 timeout=30,
#             ),
#             # Only expose tools with Gemini-compatible schemas.
#             # The complex create/update tools use enum on non-STRING types
#             # which Gemini's function calling API rejects.
#             tool_filter=["API-post-search", "API-get-page", "API-retrieve-a-user",
#                          "API-get-self", "API-get-users"],
#         )

root_agent = Agent(
    name="agent",
    model=DEMO_AGENT_MODEL,
    tools=[google_search],
    instruction="""You are a helpful assistant.""",
    description="A simple agent that can search the web.",
)

