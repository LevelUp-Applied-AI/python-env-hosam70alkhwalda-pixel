from pathlib import Path
import runpy
p = Path('tests/src/smoke_test.py').resolve()
print('script path ->', p)
ns = runpy.run_path(str(p))
print('\nnamespace keys ->', sorted(k for k in ns.keys() if not k.startswith('__')))
if 'df' in ns:
    df = ns['df']
    print('\ndf shape ->', df.shape)
    print('\ndf head:\n', df.head().to_string())
else:
    print('\nNo df in namespace')
