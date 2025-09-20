import inspect
import google.adk.agents as a
print('Module members containing InvocationContext or helpers:')
for name in dir(a):
    if 'Invocation' in name or 'invocation' in name.lower() or name in ('construct','root_agent','find_agent'):
        print('-', name)

# Try to find an InvocationContext class
from inspect import getmembers, isclass
for modname in ['llm_agent','base_agent','invocation']:
    mod = getattr(a, modname, None)
    if not mod:
        continue
    print('\nInspecting module:', modname)
    for name,obj in getmembers(mod, isclass):
        if 'Invocation' in name or 'Context' in name:
            print('Class:', name, '->', obj)
            try:
                print('  sig:', inspect.signature(obj))
            except Exception as e:
                print('  sig error', e)
