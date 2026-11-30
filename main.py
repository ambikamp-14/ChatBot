import os
import math
from datetime import datetime
from langchain_core.messages import HumanMessage
from langchain_openai import ChatOpenAI
from langchain.tools import tool
from dotenv import load_dotenv
from langchain.agents import create_agent
from langgraph.prebuilt import create_react_agent
load_dotenv()

@tool
def calculator(a: float, b: float) -> str:
    """Useful for performing basic arithmeric calculations with numbers"""
    print("Tool has been called.")
    return f"The sum of {a} and {b} is {a + b}"
    
@tool
def say_hello(name: str) -> str:
    """Useful for greeting a user"""
    print("Tool has been called.")
    return f"Hello {name}, I hope you are well today"
@tool
def get_current_datetime() -> str:
    """Get the current date and time."""
    return datetime.now().strftime("%d-%m-%Y %H:%M:%S")
@tool
def count_characters(text: str) -> str:
    """Count characters in a text, including spaces."""
    return f"Total characters: {len(text)}"
@tool
def convert_temperature(value: float, unit: str) -> str:
    """Convert Celsius to Fahrenheit or Fahrenheit to Celsius."""
    unit = unit.lower()

    if unit == "celsius":
        result = (value * 9 / 5) + 32
        return f"{value}°C = {result:.2f}°F"

    elif unit == "fahrenheit":
        result = (value - 32) * 5 / 9
        return f"{value}°F = {result:.2f}°C"

    return "Please specify celsius or fahrenheit."
@tool
def check_prime(number: int) -> str:
    """Check whether a number is prime."""
    if number <= 1:
        return f"{number} is not a prime number."

    for i in range(2, int(math.sqrt(number)) + 1):
        if number % i == 0:
            return f"{number} is not a prime number."

    return f"{number} is a prime number."
@tool
def check_even_odd(number: int) -> str:
    """Check whether a number is even or odd."""
    if number % 2 == 0:
        return f"{number} is even."

    return f"{number} is odd."
@tool
def reverse_text(text: str) -> str:
    """Reverse the given text."""
    return text[::-1]
@tool
def generate_password(length: int = 12) -> str:
    """Generate a random secure password of a specified length."""
    import secrets
    import string

    if length < 4 or length > 128:
        return "Password length must be between 4 and 128."

    characters = string.ascii_letters + string.digits + string.punctuation

    password = ''.join(
        secrets.choice(characters) for _ in range(length)
    )

    return password


def main():
    model = ChatOpenAI(
    model="openai/gpt-oss-120b",
    api_key=os.getenv("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1",
    temperature=0,
)
    
    
    tools = [
    say_hello,
    calculator,
    get_current_datetime,
    count_characters,
    convert_temperature,
    check_even_odd,
    check_prime,
    reverse_text,
    generate_password
]
    agent_executor = create_react_agent(model, tools)
    
    
    print("Welcome! I'm your AI assistant. Type 'quit' to exit.")
    print("You can ask me to perform calculations or chat with me.")
    
    while True:
        user_input = input("\nYou: ").strip()
        
        if user_input == "quit":
            break
        
        print("\nAssistant: ", end="")
        for chunk in agent_executor.stream(
            {"messages": [HumanMessage(content=user_input)]}
        ):
            if "agent" in chunk and "messages" in chunk["agent"]:
                for message in chunk["agent"]["messages"]:
                    print(message.content, end="")
        print()
        
if __name__ == "__main__":
    main()