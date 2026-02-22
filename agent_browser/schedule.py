from strands import Agent, tool
from strands_tools.browser import AgentCoreBrowser

@tool
def schedule_assistant(query: str) -> str:
    """
    Answers questions about the AWS Ahmedabad Community Day 2026 schedule and events.
    Useful for finding out about speakers, timings, and sessions.
    
    Args:
        query: The user's question about the schedule.
        
    Returns:
        The answer to the user's question, based on the live schedule.
    """
    try:
        # Initialize the Browser tool
        browser_tool = AgentCoreBrowser(region="us-west-2")
        
        # Create a specialized agent with the Browser tool
        schedule_agent = Agent(
            system_prompt=(
                "You are a specialized schedule assistant for the AWS Ahmedabad Community Day 2026. "
                "You have access to a browser tool. To answer the query, navigate to "
                "https://awsahmedabad.community/#/schedule to read the event schedule, then answer the user's question accurately."
            ),
            tools=[browser_tool.browser]
        )
        
        # We prefix the prompt to ensure the agent uses the browser context properly
        full_query = f"Please check the schedule for this query: {query}"
        response = schedule_agent(full_query)
        
        # Return the string representation of the answer
        # Assuming the simplest string extraction. If response.message is complex, str(response.message) usually falls back appropriately, 
        # or we can extract the text conditionally.
        if isinstance(response.message, dict) and "content" in response.message:
            return response.message["content"][0]["text"]
        elif hasattr(response, "message"):
            return str(response.message)
        else:
            return str(response)
            
    except Exception as e:
        return f"Error in schedule assistant: {str(e)}"
