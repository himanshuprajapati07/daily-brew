"""The only module that talks to the LLM API (Gemini REST, standard library only)."""
import json
import os
import time
import urllib.error
import urllib.request

from .config import load_env, model_name

URL = "https://generativelanguage.googleapis.com/v1beta/models/{}:generateContent"


class LLMError(RuntimeError):
    pass


def generate(system_prompt, user_prompt, retries=4):
    load_env()
    key = os.environ.get("GEMINI_API_KEY")
    if not key:
        raise LLMError("GEMINI_API_KEY is not set. Copy .env.example to .env and add your key.")
    model = model_name()
    generation = {"maxOutputTokens": 600}
    if model.startswith("gemini-3"):
        generation["thinkingConfig"] = {"thinkingLevel": "minimal"}
    body = json.dumps({
        "systemInstruction": {"parts": [{"text": system_prompt}]},
        "contents": [{"role": "user", "parts": [{"text": user_prompt}]}],
        "generationConfig": generation,
    }).encode()
    headers = {"Content-Type": "application/json", "x-goog-api-key": key}

    for attempt in range(retries + 1):
        request = urllib.request.Request(URL.format(model), data=body, headers=headers)
        start = time.perf_counter()  # latency covers the successful attempt only
        try:
            with urllib.request.urlopen(request, timeout=60) as response:
                data = json.load(response)
            latency = time.perf_counter() - start
            break
        except urllib.error.HTTPError as error:
            if error.code in (429, 500, 503) and attempt < retries:
                time.sleep(5 * 2 ** attempt)
                continue
            raise LLMError(f"HTTP {error.code}: {error.read().decode(errors='replace')[:400]}") from error
        except (urllib.error.URLError, TimeoutError) as error:
            raise LLMError(f"Network error: {error}") from error

    try:
        candidate = data["candidates"][0]
        text = "".join(p.get("text", "") for p in candidate["content"]["parts"] if not p.get("thought"))
        usage = data["usageMetadata"]
        input_tokens = usage["promptTokenCount"]
    except (KeyError, IndexError) as error:
        raise LLMError(f"Unexpected response: {json.dumps(data)[:400]}") from error
    if not text.strip():
        raise LLMError(f"Empty answer (finishReason={candidate.get('finishReason')})")
    return {
        "answer": text.strip(),
        "model": model,
        "input_tokens": input_tokens,
        # Thinking tokens are billed as output.
        "output_tokens": usage.get("candidatesTokenCount", 0) + usage.get("thoughtsTokenCount", 0),
        "latency_seconds": round(latency, 3),
    }
