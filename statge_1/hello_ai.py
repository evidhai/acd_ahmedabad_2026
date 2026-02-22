import sys
import os

# Add the parent directory to sys.path to easily import the agent_browser package
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from strands import Agent
from strands_tools import calculator, current_time
from agent_browser.schedule import schedule_assistant

def main():
    """
    A simple interactive CLI agent using the Strands framework.
    """
    print("Initializing Strands Agent...")
    
    # Initialize the agent with some basic built-in tools and a custom persona
    agent = Agent(
        tools=[calculator, current_time, schedule_assistant],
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
