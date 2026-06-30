# PURPOSE

Doc to maintain architectural decisions and design questions.
---

## Design Questions

Typical Agentic AI projects would follow similar design. The main roles/abstractions that would be present in an agentic ai project would be centered around the following.

1. Agent - For defining the overall blueprint for an agent. Acts like the base class from which specialized agents inherit their properties.
2. Planner - Responsible for planning the steps and what should happen next. Decides which execution step we are in and calls the next one.
3. Model Provider - Houses which all models exists and calls the relevant model
4. Tool registry - The tool hub. Knows all the tools that are present in the project.
5. Tool dispatcher - In charge of calling the tool and getting its output
6. Memory - For storing and retrieving context
7. Evaluator - Invoked when we want to evaluate quality/correctness of output

### Q1: What should the responsibilities of `agent.py` be?
The agent.py should be the main blueprint for creation of an agent. The agent.py should hold act like the base class from which specialized agents are created.

### Q2: Should `llm.py` know anything about tools?
No, llm.py should only be used for creating a conenction to a LLM/model. It should be responsible for all functionalities which would be common for different models. For example, authentication, retries, streaming, token counting etc should be handled by llm.py

### Q3: Should individual tools know anything about the LLM?
No, individual tools would exist in the tools.py file, but they won't know anything about the LLM. This file should be called by a planner or tool dispatcher module for particular tools.

### Q4: If we want to support multiple models later (e.g. GPT, Claude, Mistral, Gemini, local models), where should that abstraction live?
It should exist in a model provider/model abstraction class. This class can be further used either in models.py or in separate model classes for each model that we support

### Q5: What information should flow between components?
Depending on which components we are talking about, the information flow would be different. For example, between agents.py and prompts.py, string should flow. Between models.py and agents.py it would be more beneficial to have a pydantic model defined. This would make sure that something like a model response is always validated against the pydantic basemodel that we have defined.