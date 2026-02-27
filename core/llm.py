import os
import requests
from typing import List, Union, Dict, Any

# ----------------------------------------------------------------------
# Configuration – can be overridden by environment variables for flexibility
# ----------------------------------------------------------------------
VLLM_URL: str = os.getenv("VLLM_URL", "http://localhost:8001/v1/chat/completions")
MODEL_NAME: str = os.getenv("VLLM_MODEL", "openai/gpt-oss-120b")

# ----------------------------------------------------------------------
def ask_llm(
    messages: Union[
        str,
        Dict[str, str],
        List[Union[Dict[str, str], str]],
    ],
    temperature: float = 0.2,
    max_tokens: int = 2000,
    timeout: int = 30,
) -> str:
    """
    Send a chat completion request to a locally‑hosted vLLM server and
    return the generated text.

    Parameters
    ----------
    messages : Union[str, Dict[str, str], List[Union[Dict[str, str], str]]]
        Either a raw prompt string, a single message dict, a list of chat
        messages in the OpenAI chat format (each dict must contain ``role``
        and ``content``), or a simple list of user‑only strings.  Mixed
        lists containing both strings and dicts are also accepted – strings
        are treated as user messages.
    temperature : float, optional
        Sampling temperature for the model. Must be between 0 and 2.
        Default is ``0.2``.
    max_tokens : int, optional
        Maximum number of tokens to generate. Must be a positive integer.
        Default is ``2000``.
    timeout : int, optional
        HTTP request timeout in seconds. Must be a positive integer.
        Default is ``30`` seconds.

    Returns
    -------
    str
        The content of the model's response.

    Raises
    ------
    ValueError
        If ``messages`` is an empty list or an empty string, or if the
        structure of ``messages`` is invalid, or if ``temperature``,
        ``max_tokens`` or ``timeout`` have illegal values.
    RuntimeError
        If the HTTP request fails or the response payload is malformed.
    """
    print("[LLM] Sending request to local AMD vLLM...")

    # ------------------------------------------------------------------
    # Normalise ``messages`` to the OpenAI chat format
    # ------------------------------------------------------------------
    if isinstance(messages, str):
        # Single prompt string
        if not messages.strip():
            raise ValueError("Prompt string must not be empty.")
        messages = [{"role": "user", "content": messages}]
    elif isinstance(messages, dict):
        # Single message dict – validate it and wrap in a list
        if "role" not in messages or "content" not in messages:
            raise ValueError("Message dict must contain 'role' and 'content' keys.")
        if not isinstance(messages["role"], str) or not isinstance(messages["content"], str):
            raise ValueError("'role' and 'content' in the message dict must be strings.")
        messages = [messages]
    elif isinstance(messages, list):
        if not messages:
            raise ValueError("Message list must contain at least one entry.")

        normalised: List[Dict[str, str]] = []
        for idx, msg in enumerate(messages):
            if isinstance(msg, str):
                # Treat plain strings as user messages (skip empties)
                if msg.strip():
                    normalised.append({"role": "user", "content": msg})
                continue

            if not isinstance(msg, dict):
                raise ValueError(
                    f"Message at index {idx} is not a dict or string (got {type(msg).__name__})."
                )
            if "role" not in msg or "content" not in msg:
                raise ValueError(
                    f"Message at index {idx} must contain 'role' and 'content' keys."
                )
            if not isinstance(msg["role"], str) or not isinstance(msg["content"], str):
                raise ValueError(
                    f"'role' and 'content' in message at index {idx} must be strings."
                )
            normalised.append(msg)

        if not normalised:
            raise ValueError("All provided messages are empty or invalid.")
        messages = normalised
    else:
        raise ValueError(
            "`messages` must be a string, a dict, or a list of message dicts/strings."
        )

    # ------------------------------------------------------------------
    # Validate numeric parameters
    # ------------------------------------------------------------------
    if not (0.0 <= temperature <= 2.0):
        raise ValueError("`temperature` must be between 0 and 2.")
    if not isinstance(max_tokens, int) or max_tokens <= 0:
        raise ValueError("`max_tokens` must be a positive integer.")
    if not isinstance(timeout, (int, float)) or timeout <= 0:
        raise ValueError("`timeout` must be a positive number of seconds.")

    payload: Dict[str, Any] = {
        "model": MODEL_NAME,
        "messages": messages,
        "temperature": temperature,
        "max_tokens": max_tokens,
    }

    try:
        response = requests.post(VLLM_URL, json=payload, timeout=timeout)
    except requests.RequestException as exc:
        # Network‑level errors (connection problems, timeouts, etc.)
        raise RuntimeError(f"Failed to reach vLLM server at {VLLM_URL}: {exc}") from exc

    if response.status_code != 200:
        # Propagate server‑side error details for easier debugging
        raise RuntimeError(
            f"vLLM request failed with status {response.status_code}: {response.text}"
        )

    try:
        result = response.json()["choices"][0]["message"]["content"]
    except (KeyError, IndexError, ValueError) as exc:
        raise RuntimeError(
            f"Unexpected response format from vLLM: {response.text}"
        ) from exc

    print("[LLM] Response received.")
    return result