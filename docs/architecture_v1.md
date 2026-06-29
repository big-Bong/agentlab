# PURPOSE

Doc to maintain architectural decisions and design questions.
---

## Design Questions

### Q1: What should the responsibilities of `agent.py` be?
The agent.py should be the main blueprint for creating and triggering an agent. The agent.py should hold all my agents which will be used in the agent lab project. It should only contain the logic for creating a new agent, calling a tool or calling a model etc. The actual tool or llm call should happen in a different file

### Q2: Should `llm.py` know anything about tools?
No, llm.py should only be used for creating a conenction to a LLM/model.

### Q3: Should individual tools know anything about the LLM?
No, individual tools would exist in the tools.py file, but they won't know anything about the LLM. The agent.py would call on tool.py and llm.py to execute a particular tool and use the LLMs

### Q4: If we want to support multiple models later (e.g. GPT, Claude, Mistral, Gemini, local models), where should that abstraction live?
In models.py

### Q5: What information should flow between components?
Depending on which components we are talking about, the information flow would be different. For example, between agents.py and prompts.py, string should flow. Between models.py and agents.py it would mostly be a python object.