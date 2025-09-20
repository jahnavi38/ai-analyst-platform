import inspect
import google.adk.agents.base_agent as base
print('base_agent file:', base.__file__)
print('\n--- BaseAgent.run_async source (first 400 lines) ---\n')
src = inspect.getsource(base.BaseAgent.run_async)
print('\n'.join(src.splitlines()[:400]))

print('\n--- BaseAgent.__call__ source (if present) ---\n')
try:
    src2 = inspect.getsource(base.BaseAgent.__call__)
    print('\n'.join(src2.splitlines()[:200]))
except Exception as e:
    print('no __call__ source or not present:', e)
