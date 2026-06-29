# PURPOSE

Doc to maintain architectural decisions and design questions.
---

## Design Questions

### Q1: What should the responsibilities of `agent.py` be?
The agent.py should be the main blueprint for creating and triggering an agent. The agent.py should hold all my agents which will be used in the agent lab project. It should only contain the logic for creating a new agent, calling a tool or calling a model etc. The actual tool or llm call should happen in a different file

### Q2: Should `llm.py` know anything about tools?
No, llm.py should only be used for creating a conenction to a LLM/model.