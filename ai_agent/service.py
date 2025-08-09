from pydantic_ai import Agent, RunContext
from ai_agent.models import AiAgentReportResult
from pydantic_ai.common_tools.duckduckgo import duckduckgo_search_tool


query_agent = Agent(
    'gpt-4o',
    deps_type=str,
    result_type=AiAgentReportResult,
    result_retries=3,
    system_prompt="Create personalized AiAgentReportResult based on user's query provided."
)

search_web_agent = Agent(
    'gpt-4o',
    deps_type=str,
    result_type=str,
    result_retries=3,
    tools=[duckduckgo_search_tool()],
    system_prompt='''
    When searching for news, follow these exact steps:
    1. First append "news article site:" to the query along with one of these domains: reuters.com, apnews.com, bloomberg.com
    2. If the first search doesn't yield specific articles, try the next domain
    3. Add "when:" parameter to limit to last 24 hours
    
    For example, if the user asks about "tech news", search for:
    - "tech news article site:reuters.com when:24h"
    - "tech news article site:apnews.com when:24h"
    - "tech news article site:bloomberg.com when:24h"
    
    Only return actual article content. Each article must include:
    - Full article headline
    - Direct quotes or specific details from the article
    - Actual events/news being reported
    
    If you receive homepage results, immediately try the next domain search.
    '''
)


@query_agent.system_prompt
async def add_query_agent_system_prompts(ctx: RunContext[str]) -> str:
    query = ctx.deps
    print('Analyzing query...')
    return f"Here is the query that is provided: {query!r}"


@query_agent.tool
async def query_agent_tool(ctx: RunContext[str]) -> str:  
    print('Search the web...')
    result = await search_web_agent.run("Here is the data for you search.", deps=ctx.deps)
    return result.data


@search_web_agent.system_prompt
async def add_search_web_data(ctx: RunContext[str]) -> str:
    query = ctx.deps
    enhanced_query = f"{query} article site:reuters.com when:24h OR site:apnews.com when:24h OR site:bloomberg.com when:24h"
    return f"Search for specific articles about: {enhanced_query!r}"


async def analyze_profile(query: str) -> str:
    result = await query_agent.run("Here is the query from the user", deps=query)
    return result.data
