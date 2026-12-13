import httpx
from .config import MODEL_BASE_URL, MODEL_NAME, MODEL_API_KEY, REQUEST_TIMEOUT_SECONDS

async def generate_plan(title: str, description: str) -> str:
    if not (MODEL_BASE_URL and MODEL_NAME):
        return (f"1. Inspect the target repository and current working tree.\n"
                f"2. Convert the request into explicit acceptance criteria.\n"
                f"3. Implement the smallest safe change: {title}.\n"
                f"4. Add or update automated tests.\n"
                f"5. Run tests, inspect the diff, and report evidence.\n\n"
                f"Request: {description}\n\n"
                "Fallback planner used: configure MODEL_BASE_URL and MODEL_NAME to enable a compatible local model.")
    headers={"Authorization":f"Bearer {MODEL_API_KEY}"} if MODEL_API_KEY else {}
    payload={"model":MODEL_NAME,"messages":[{"role":"system","content":"You are a cautious senior software engineer. Return a concise actionable implementation plan with acceptance criteria. Do not claim execution."},{"role":"user","content":f"Title: {title}\nRequest: {description}"}],"temperature":0.2}
    async with httpx.AsyncClient(timeout=REQUEST_TIMEOUT_SECONDS) as client:
        r=await client.post(f"{MODEL_BASE_URL}/chat/completions",json=payload,headers=headers); r.raise_for_status()
        return r.json()["choices"][0]["message"]["content"]
