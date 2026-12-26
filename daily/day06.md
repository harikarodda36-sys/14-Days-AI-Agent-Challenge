@'
# Day 6 – Chat History and Trimming

## Objective
Understand how an LLM uses conversation history and how trimming affects its ability to remember earlier messages.

## Implementation
- Built a terminal-based chatbot called StudyBuddy.
- Implemented `chat(history, user_text)` in `studybuddy/chat.py`.
- Added a system prompt defining StudyBuddy's personality.
- Passed previous conversation messages to the LLM.
- Implemented message-based trimming using `message_based_trim()`.
- Implemented token-based trimming using LangChain's `trim_messages()`.
- Added a function to estimate conversation token usage.

## Experiment 1 – Before Message Trimming
I introduced myself by sharing my name and college.
After discussing other topics, I asked StudyBuddy to recall my name.

**Observation:** StudyBuddy successfully recalled my name and college from the conversation history.

## Experiment 2 – After Message Trimming
I introduced myself again and then discussed Python concepts.
After several exchanges, I asked StudyBuddy to recall my name.

**Observation:** StudyBuddy could not recall my name reliably. It continued responding to the earlier Python discussion.

## Types of Trimming

### 1. Message-Based Trimming
Keeps the system message and the last four individual messages.

### 2. Token-Based Trimming
Uses LangChain's `trim_messages()` with an approximate token counter to keep conversation history within a specified token budget (2,000 tokens in our implementation).

## What I Learned
1. LLMs do not automatically remember previous conversations.
2. Conversation history provides context to the LLM.
3. Message-based trimming limits history by the number of messages.
4. Token-based trimming limits history by token count.
5. Trimming can remove older information that may be useful later.
6. Permanent memory is different from short-term conversation history.

## Conclusion
Conversation history provides short-term context to a chatbot. Trimming helps control the amount of context sent to the LLM, but it can also remove useful information.

Permanent memory is a separate feature that can be explored in future improvements.

## Note
This experiment tested name and college recall. The exam-date recall exercise from the challenge instructions has not yet been tested.
'@ | Set-Content -Encoding UTF8 daily\day06.md