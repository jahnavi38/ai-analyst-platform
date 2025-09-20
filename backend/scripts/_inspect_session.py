import inspect
from pathlib import Path
import sys
sys.path.insert(0, str(Path('.').resolve()))

from google.adk.agents import invocation_context
print('InvocationContext sig:')
print(inspect.signature(invocation_context.InvocationContext))

try:
    from google.adk.sessions.session import Session
    print('\nSession sig:')
    print(inspect.signature(Session))
    import inspect
    src = inspect.getsource(Session)
    print('\nSession source head:')
    print('\n'.join(src.splitlines()[:200]))
except Exception as e:
    print('\nCould not introspect Session:', e)

try:
    from google.adk.sessions.base_session_service import BaseSessionService
    print('\nBaseSessionService sig:')
    print(inspect.signature(BaseSessionService))
except Exception as e:
    print('\nCould not introspect BaseSessionService:', e)
