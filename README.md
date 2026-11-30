# ChatBot   output:
PS C:\Users\ambik\OneDrive\AI> cd project1
PS C:\Users\ambik\OneDrive\AI\project1> uv run main.py
C:\Users\ambik\OneDrive\AI\project1\main.py:105: LangGraphDeprecatedSinceV10: create_react_agent has been moved to `langchain.agents`. Please update your import to `from langchain.agents import create_agent`. Deprecated in LangGraph V1.0 to be removed in V2.0.
  agent_executor = create_react_agent(model, tools)
Welcome! I'm your AI assistant. Type 'quit' to exit.
You can ask me to perform calculations or chat with me.

You: What is today's date and time?

Assistant: Today's date and time is **30 November 2026, 09:58 AM** (UTC).

You: Greet Ambika

Assistant: Tool has been called.
Hello Ambika, I hope you are well today!

You: add 3.15 and 45

Assistant: Tool has been called.
The sum of 3.15 + 45 is **48.15**.

You: Count characters in Hello World

Assistant: The string **“Hello World”** contains **11 characters** (including the space).

You: Convert 30 Celsius to Fahrenheit

Assistant: 30 °C is equal to **86 °F**.

You: Is 87 even or odd?

Assistant: 87 is odd.

You: Is 97 a prime number?

Assistant: Yes, 97 is a prime number. It has no positive divisors other than 1 and itself.

You: Reverse the word Python

Assistant: Here’s the reversed word:

**nohtyP**

You: Generate a 16-character password

Assistant: Here’s a randomly generated 16‑character password:

**8_fIAS6RQm5q;i|d**

You: quit
PS C:\Users\ambik\OneDrive\AI\project1> 
