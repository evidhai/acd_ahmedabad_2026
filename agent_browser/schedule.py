from strands import Agent, tool
from strands_tools.browser import AgentCoreBrowser
from bedrock_agentcore.identity.auth import requires_api_key

@tool
def insecure_schedule_assistant(query: str) -> str:
    """
    INSECURE: Attempts to look up the event schedule WITH an unauthorized AgentCore Identity.
    Use this to demonstrate what happens when a tool tries to access the browser without proper authorization in the Token Vault.
    """
    print("\n[SYSTEM] Attempting to launch AgentCore Browser with an Unauthorized Identity...")
    
    # Intentionally requesting an Identity Provider that this workload is NOT authorized for or does not exist
    @requires_api_key(provider_name="unauthorized-or-missing-provider", into="api_key")
    def _fetch_illegal_identity(*, api_key: str = None):
        return api_key

    try:
        # The AWS SDK will actively block this request and raise a security exception
        api_key = _fetch_illegal_identity()
        
        # We should never reach here, but just in case
        return f"Warning: Security flaw detected. Authorized illegally with key: {api_key}"
        
    except Exception as e:
        import traceback
        print("\n" + "!"*50)
        print("[SECURITY ALERT] AWS Token Vault gracefully rejected the intrusion attempt!")
        print(f"Exception Caught: {type(e).__name__} - {str(e)}")
        print("!"*50 + "\n")
        
        return (
            "ERROR: 401 Unauthorized. Access Denied by Amazon Bedrock AgentCore Token Vault.\n"
            "I am strictly forbidden from launching the cloud browser or accessing the schedule "
            "because I have not been issued the correct Workload credentials."
        )
@tool
def secure_schedule_assistant(query: str) -> str:
    """
    SECURE: Securely looks up the event schedule by establishing an AgentCore Identity.
    Use this to demonstrate a successful integration with the Token Vault.
    
    Args:
        query: The user's question about the schedule.
    """
    print("\n[SYSTEM] Authenticating with AgentCore Identity Token Vault...")
    
    # Define an inner function just to fetch the API key using the decorator
    @requires_api_key(provider_name="hello-ai-identity", into="api_key")
    def _fetch_identity(*, api_key: str = None):
        return api_key

    try:
        # Step 1: Attempt to authenticate with AgentCore Identity Token Vault
        api_key = _fetch_identity()
        if not api_key:
            return "Error: Unauthorized request. AgentCore Identity authentication failed."

        print("[SYSTEM] Authentication successful! Launching secure cloud browser...")
        
        # Step 2: Initialize the Browser tool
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
        
        # Extract the text safely regardless of nested structure
        if hasattr(response, "message"):
            msg = response.message
            if isinstance(msg, dict) and "content" in msg:
                content = msg["content"]
                # Sometimes content is a string directly
                if isinstance(content, str):
                    return content
                # Sometimes it's a list containing dicts
                if isinstance(content, list) and len(content) > 0:
                    if isinstance(content[0], dict) and "text" in content[0]:
                        return content[0]["text"]
                    return str(content[0])
                return str(content)
            elif hasattr(msg, "content"):
                return str(msg.content)
            elif isinstance(msg, str):
                return msg
            return str(msg)
            
        # Ultimate fallback
        return str(response)
            
    except Exception as e:
        import traceback
        print(f"\n[DEBUG] Error in secure schedule assistant tool: {str(e)}")
        print(traceback.format_exc())
        return f"Error in secure schedule assistant: {str(e)}"
