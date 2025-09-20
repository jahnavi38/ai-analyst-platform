from typing import Any, Dict, Optional
import inspect
import asyncio
from uuid import uuid4

try:
    from google.adk.agents.invocation_context import InvocationContext
    from google.adk.sessions.session import Session
    from google.adk.sessions.base_session_service import BaseSessionService
    from google.genai.types import Content
    ADK_TYPES_AVAILABLE = True
except Exception:
    # If these imports fail, the helper will not work; caller should fall back
    InvocationContext = None  # type: ignore
    Session = None  # type: ignore
    BaseSessionService = None  # type: ignore
    Content = None  # type: ignore
    ADK_TYPES_AVAILABLE = False


def _normalize_event(ev: Any) -> Optional[Dict[str, Any]]:
    # Attempt multiple ways to extract a dict payload from an event
    if ev is None:
        return None
    for getter in ("model_dump", "dict", "to_dict", "json"):
        if hasattr(ev, getter):
            try:
                val = getattr(ev, getter)()
                if isinstance(val, str) and getter == "json":
                    import json

                    return json.loads(val)
                if isinstance(val, dict):
                    return val
            except Exception:
                pass
    # Fallback: try to read attributes
    if hasattr(ev, "content"):
        c = getattr(ev, "content")
        if hasattr(c, "text"):
            return {"text": getattr(c, "text")}
    # Last resort: try converting to dict
    try:
        return dict(ev)
    except Exception:
        return None


async def _collect_async_gen(agen):
    last = None
    async for ev in agen:
        last = ev
    return last


def run_agent_and_collect(agent: Any, user_input: Any) -> Dict[str, Any]:
    """Build a minimal InvocationContext, call agent.run_async and return the final payload as dict.

    This is a best-effort compatibility helper. It returns an empty dict on failure.
    """
    if not ADK_TYPES_AVAILABLE:
        raise RuntimeError("ADK helper types not available")

    # Create minimal session and session service
    session = Session(id=str(uuid4()), app_name="ai-analyst", user_id="local")
    session_service = BaseSessionService()

    # Build InvocationContext
    ctx = InvocationContext(
        session_service=session_service,
        session=session,
        invocation_id=str(uuid4()),
        agent=agent,
        user_content=None,
    )

    # Call run_async and collect events
    agen = agent.run_async(ctx)
    # agen may be async generator; run it
    try:
        if inspect.isasyncgen(agen):
            ev = asyncio.run(_collect_async_gen(agen))
        elif inspect.isawaitable(agen):
            ev = asyncio.run(agen)
        else:
            # Unexpected return type
            ev = agen
    except Exception:
        # On any failure return empty
        return {}

    norm = _normalize_event(ev)
    return norm or {}
