import inspect
import google.adk.agents as a
print('Agent class:', a.Agent)
for name in ('__call__','run_async','run_live','run'):
    if hasattr(a.Agent, name):
        print(name, 'sig->', inspect.signature(getattr(a.Agent, name)))
    else:
        print(name, 'not found')
print('\nModule doc:', a.Agent.__doc__[:400])
