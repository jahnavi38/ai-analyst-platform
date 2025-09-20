import sys
import importlib
import importlib.util
from importlib import metadata

print('Python executable:', sys.executable)

for mod in ['google', 'google.adk', 'google.adk.agents']:
    try:
        spec = importlib.util.find_spec(mod)
        print(f"find_spec('{mod}'):", spec)
        if spec and spec.origin:
            print(f"  origin: {spec.origin}")
    except Exception as e:
        print(f"Error finding spec for {mod}: {e}")

# Try direct import and show module file
try:
    import google.adk.agents as ga
    print('Imported google.adk.agents:', ga)
    print('module file:', getattr(ga, '__file__', None))
except Exception as e:
    print('Import google.adk.agents failed:', type(e).__name__, e)

# List installed distributions with 'google' or 'adk' in the name
print('\nInstalled distributions (matching google/adk):')
for dist in metadata.distributions():
    name = dist.metadata['Name'] if 'Name' in dist.metadata else None
    if not name:
        continue
    lname = name.lower()
    if 'google' in lname or 'adk' in lname:
        print('-', name, dist.version)

# Show pip show attempts via importlib.metadata (best effort)
print('\nPackages that import as "google.adk":')
for name in ['google-adk', 'google_adk', 'google', 'google-cloud-adk']:
    try:
        ver = metadata.version(name)
        print(f'  {name} -> {ver}')
    except Exception:
        pass
