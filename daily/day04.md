# Day 4 – Prompt Templates and My First Chain

## What I learned
- Prompt templates help create reusable prompts using variables.
- LCEL connects prompts, language models, and output parsers using the pipe operator.
- StrOutputParser converts model responses into plain text.
- The batch() method runs a chain on multiple inputs.

## Workflow vs Agent
A workflow follows predefined steps, while an agent can decide which steps or tools to use based on the task.

## What I built
- explain_chain: Explains a topic at a selected learning level.
- study_chain: Converts an explanation into three revision points.

## Chain Structure
Prompt → LLM → StrOutputParser

## Topics tested
- Tokens
- Temperature
- Context window

## Key takeaway
I built and tested a two-step LCEL workflow using LangChain.
