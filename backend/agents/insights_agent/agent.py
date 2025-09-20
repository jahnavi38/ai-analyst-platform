from typing import Dict, Any
import inspect
import asyncio

try:
    from google.adk.agents import Agent
    ADK_AVAILABLE = True
except Exception:
    Agent = None  # type: ignore
    ADK_AVAILABLE = False

AGENT_NAME = "insights_agent"


if ADK_AVAILABLE:
    root_agent = Agent(
        name=AGENT_NAME,
        model="gemini-2.0-flash",
        description="Insights agent to produce recommendations and investment insights",
        instruction='''
        You are an insights assistant. Given structured analysis JSON produce a set
        of investment-oriented insights, a short summary, and suggested actions.
        ''',
    )
else:
    class _MissingADK:
        def __init__(self):
            self.name = AGENT_NAME

        def __call__(self, *args, **kwargs):
            raise ImportError(
                "google.adk is not installed. Install google-adk[database]==0.3.0 "
                "and related dependencies to enable ADK agents."
            )

        def run(self, *args, **kwargs):
            return self.__call__(*args, **kwargs)

    root_agent = _MissingADK()


def _normalize_response(resp: Any) -> Dict[str, Any]:
    if resp is None:
        return {}
    if hasattr(resp, "to_dict"):
        return resp.to_dict()
    if hasattr(resp, "dict"):
        try:
            return resp.dict()
        except Exception:
            pass
    if hasattr(resp, "model_dump"):
        try:
            return resp.model_dump()
        except Exception:
            pass
    try:
        return dict(resp)
    except Exception:
        return {}


def call_agent_run(analysis_json: Dict[str, Any]) -> Dict[str, Any]:
    # Try ADK compatibility helper first
    try:
        from backend.agents.adk_compat import run_agent_and_collect
    except Exception:
        run_agent_and_collect = None

    if ADK_AVAILABLE and run_agent_and_collect is not None:
        try:
            result = run_agent_and_collect(root_agent, analysis_json)
            return _normalize_response(result)
        except Exception:
            pass

    # Fallback: best-effort call logic
    if callable(root_agent):
        try:
            result = root_agent(analysis_json)
            if inspect.isawaitable(result):
                result = asyncio.run(result)
            elif inspect.isasyncgen(result):
                async def _collect(agen):
                    last = None
                    async for item in agen:
                        last = item
                    return last

                result = asyncio.run(_collect(result))
        except TypeError:
            if hasattr(root_agent, "run_async"):
                agen = root_agent.run_async(analysis_json)
                if inspect.isasyncgen(agen):
                    async def _collect2(agen2):
                        last = None
                        async for item in agen2:
                            last = item
                        return last

                    result = asyncio.run(_collect2(agen))
                elif inspect.isawaitable(agen):
                    result = asyncio.run(agen)
                else:
                    result = agen
            elif hasattr(root_agent, "run_live"):
                result = root_agent.run_live(analysis_json)
            elif hasattr(root_agent, "run"):
                result = root_agent.run(analysis_json)
            else:
                raise
    else:
        if hasattr(root_agent, "run"):
            result = root_agent.run(analysis_json)
        elif hasattr(root_agent, "run_async"):
            agen = root_agent.run_async(analysis_json)
            if inspect.isasyncgen(agen):
                async def _collect3(agen3):
                    last = None
                    async for item in agen3:
                        last = item
                    return last

                result = asyncio.run(_collect3(agen))
            elif inspect.isawaitable(agen):
                result = asyncio.run(agen)
            else:
                result = agen
        elif hasattr(root_agent, "run_live"):
            result = root_agent.run_live(analysis_json)
        else:
            raise RuntimeError("Agent object has no callable interface")

    return _normalize_response(result)
