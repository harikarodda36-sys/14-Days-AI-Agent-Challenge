from langchain_core.messages.utils import (
    count_tokens_approximately,
    trim_messages
)


def message_based_trim(history, max_messages=4):
    """Keep the system message and the last four messages."""

    if not history:
        return history

    system_message = history[0]
    recent_messages = history[1:][-max_messages:]

    return [system_message] + recent_messages


def token_based_trim(history, max_tokens=2000):
    """Keep the system message and recent messages within a token budget."""

    if not history:
        return history

    return trim_messages(
        history,
        max_tokens=max_tokens,
        token_counter=count_tokens_approximately,
        strategy="last",
        include_system=True,
        allow_partial=False
    )


def count_history_tokens(history):
    """Estimate the number of tokens in the conversation."""

    return count_tokens_approximately(history)