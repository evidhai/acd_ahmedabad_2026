import sys
import os
from datetime import datetime

# Add the parent directory to sys.path to easily import the agent_browser package
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from strands import Agent
from strands_tools import calculator, current_time
from agent_browser.schedule import insecure_schedule_assistant, secure_schedule_assistant
from bedrock_agentcore.memory.integrations.strands.config import AgentCoreMemoryConfig
from bedrock_agentcore.memory.integrations.strands.session_manager import AgentCoreMemorySessionManager

def main():
    """
    A simple interactive CLI agent using the Strands framework.
    """
    print("Initializing Strands Agent with Memory...")
    
    MEM_ID = "HelloAIMemory_20260222135652-zc45bcGbBm"
    
    ACTOR_ID = "test_actor_id_%s" % datetime.now().strftime("%Y%m%d%H%M%S")
    SESSION_ID = "test_session_id_%s" % datetime.now().strftime("%Y%m%d%H%M%S")

    agentcore_memory_config = AgentCoreMemoryConfig(
        memory_id=MEM_ID,
        session_id=SESSION_ID,
        actor_id=ACTOR_ID
    )
    
    # Use context manager to ensure messages are flushed on exit
    with AgentCoreMemorySessionManager(
        agentcore_memory_config=agentcore_memory_config,
        region_name="us-east-1"
    ) as session_manager:
        
        # Initialize the agent with some basic built-in tools and a custom persona
        agent = Agent(
            tools=[calculator, current_time, insecure_schedule_assistant, secure_schedule_assistant],
            session_manager=session_manager,
            system_prompt=(
                "You are a helpful, enthusiastic AI assistant for the AWS Ahmedabad Community Day 2026. "
                "You help answer questions about AWS technologies, event schedules, speakers, "
                "and general tech talk topics. Always keep your tone welcoming and informative, "
                "and incorporate the spirit of the local community if appropriate."
            )
        )
        
        print("\n" + "="*50)
        print("Welcome to the AWS Ahmedabad Community Day 2026 Assistant!")
        print("Type 'exit' or 'quit' to end the session.")
        print("="*50)
        
        while True:
            try:
                # Get input from the user
                user_input = input("\nYou: ")
                
                # Check for exit commands
                if user_input.strip().lower() in ['exit', 'quit']:
                    print("\nGoodbye!")
                    break
                    
                # Skip empty inputs
                if not user_input.strip():
                    continue
                    
                print("\nAgent:", end=" ")
                # The agent will process the message and stream the response to the console
                agent(user_input)
                
            except KeyboardInterrupt:
                print("\n\nGoodbye!")
                break
            except Exception as e:
                print(f"\nAn error occurred: {e}")

if __name__ == "__main__":
    main()
