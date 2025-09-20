from pathlib import Path
import sys
sys.path.insert(0, str(Path('.').resolve()))
from backend.agents.analysis_agent import agent as a
import inspect
print('root_agent type:', type(a.root_agent))
for name in ['__call__','construct','find_agent','find_sub_agent','run_async','run_live','root_agent']:
    print('\n--', name, '--')
    if hasattr(a.root_agent, name):
        obj = getattr(a.root_agent, name)
        print('callable?', callable(obj))
        try:
            print('sig:', inspect.signature(obj))
        except Exception as e:
            print('sig error:', e)
        try:
            print('doc:', (obj.__doc__ or '')[:400])
        except Exception as e:
            print('doc error', e)
    else:
        print('not present')

print('\ndir(root_agent) sample:')
print([n for n in dir(a.root_agent) if not n.startswith('_')][:200])
