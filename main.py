"""
Beginner Agentic AI App
========================
This is the entry point. Run this file to start the agent.
The agent will read your goal and decide which tools to use — automatically.
"""

from agent.agent import run_agent

if __name__ == "__main__":
    print("=" * 50)
    print("  Welcome to your first Agentic AI App!")
    print("=" * 50)
    print()

    # The user gives the agent a goal in plain English
    goal = input("What would you like the agent to do?\n> ")

    print()
    print("Agent is thinking...")
    print("-" * 50)

    # Hand the goal to the agent and print the result
    result = run_agent(goal)

    print()
    print("=" * 50)
    print("Final Answer:")
    print(result)
    print("=" * 50)
