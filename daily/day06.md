
@'
# Day 6 – Chat History and Trimming

## Objective
Understand how LLMs use conversation history and how trimming affects their ability to remember earlier messages.

## Implementation
- Built a terminal-based chatbot called StudyBuddy.
- Implemented `chat(history, user_text)` in `studybuddy/chat.py`.
- Added a system prompt defining StudyBuddy's personality.
- Passed previous conversation messages to the LLM.
- Implemented message-based trimming using `message_based_trim()`.
- Implemented token-based trimming using LangChain's `trim_messages()`.
- Added a function to estimate conversation token usage.

## Experiment 1 – Message-Based Trimming

**Configuration:** System message + last four individual messages.

**Test:** Introduced myself as Harika and shared my college details. Then I discussed Python concepts and asked StudyBuddy to recall my details.

**Observation:**
- StudyBuddy remembered my first name, Harika.
- StudyBuddy could not recall my college.

### Screenshots

![Message-based 1](../screenshots/Message%20based%201.png)

![Message-based 2](../screenshots/Message%20based%202.png)

![Message-based 3](../screenshots/Message%20based%203.png)

## Experiment 2 – Token-Based Trimming

**Configuration:** 200-token limit.

**Test:** Introduced myself as Harika and mentioned Artificial Intelligence. Then I discussed real-world AI applications and AI Agents before testing StudyBuddy's recall.

**Observation:**
- StudyBuddy could not identify my full name because I had only provided my first name.
- StudyBuddy could not correctly identify the first topic I mentioned, Artificial Intelligence.

### Screenshots

![Token-based 1](../screenshots/Token%20based%201.png)

![Token-based 2](../screenshots/token%20based%202.png)

![Token-based 3](../screenshots/Token%20based%203.png)

## Types of Trimming

### 1. Message-Based Trimming
Keeps the system message and the last four individual messages.

### 2. Token-Based Trimming
Uses LangChain's `trim_messages()` with an approximate token counter to keep recent conversation history within a specified token budget.

In this experiment, the chatbot used a limit of 200 tokens.

## What I Learned
1. LLMs do not automatically remember previous conversations.
2. Conversation history provides short-term context to the LLM.
3. Message-based trimming limits history by the number of messages.
4. Token-based trimming limits history by token count.
5. Trimming can remove older information that may be useful later.
6. Permanent memory is different from short-term conversation history.

## Conclusion
Message-based and token-based trimming help control the conversation history sent to an LLM. However, both methods can remove older information and affect the chatbot's ability to recall previous details.

Permanent memory can be explored as a future improvement.

## Note
The exam-date recall exercise from the challenge instructions has not yet been tested.
'@ | Set-Content -Encoding UTF8 daily\day06.md
