from typing import Dict, Any
import inspect
import asyncio

try:
    from google.adk.agents import Agent
    ADK_AVAILABLE = True
except Exception:
    Agent = None  # type: ignore
    ADK_AVAILABLE = False

AGENT_NAME = "analysis_agent"


if ADK_AVAILABLE:
    root_agent = Agent(
        name=AGENT_NAME,
        model="gemini-2.0-flash",
        description="Analysis agent for company scoring and evaluation",
        instruction='''
        You are an analysis assistant that scores startups on founder, traction,
        technology, financials, legal and market signals. Given a company JSON,
        produce a dictionary with analysis_ prefixed numeric scores and a short
        textual summary.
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
    # Handle common response shapes (pydantic, mapping-like, ADK models)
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


def call_agent_run(company_json: Dict[str, Any]) -> Dict[str, Any]:
    # If ADK compatibility helper available, use it (run_async expects InvocationContext)
    try:
        from backend.agents.adk_compat import run_agent_and_collect
    except Exception:
        run_agent_and_collect = None

    if ADK_AVAILABLE and run_agent_and_collect is not None:
        try:
            result = run_agent_and_collect(root_agent, company_json)
            return _normalize_response(result)
        except Exception:
            # Fallback to the older behavior below
            pass

    # Fallback path: best-effort attempt to call agent
    if callable(root_agent):
        try:
            result = root_agent(company_json)
            # result may be: coroutine, async-generator, or direct value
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
            # Fallbacks: run_async, run_live, run
            if hasattr(root_agent, "run_async"):
                agen = root_agent.run_async(company_json)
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
                result = root_agent.run_live(company_json)
            elif hasattr(root_agent, "run"):
                result = root_agent.run(company_json)
            else:
                raise
    else:
        # Non-callable agent object: try the common runner methods
        if hasattr(root_agent, "run"):
            result = root_agent.run(company_json)
        elif hasattr(root_agent, "run_async"):
            agen = root_agent.run_async(company_json)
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
            result = root_agent.run_live(company_json)
        else:
            raise RuntimeError("Agent object has no callable interface")

    return _normalize_response(result)
