import csv
import hashlib
import random
import re
import tempfile
from datetime import datetime, timezone
from pathlib import Path

# Each run gets its own folder, so previous results are never overwritten.
output = Path(tempfile.mkdtemp(prefix='run_', dir=Path(__file__).resolve().parent))
folder = output / 'demo_files'
folder.mkdir()
print('Results folder (relative to lab.py):', output.name, flush=True)
(folder / 'normal.txt').write_text('normal content')
(folder / 'remove.txt').write_text('temporary')
(folder / 'patterns.txt').write_text('Inert example: eval( and import os')


# Hash each harmless text file to build and compare a baseline.
def snapshot():
    return {
        p.name: hashlib.sha256(p.read_bytes()).hexdigest()
        for p in sorted(folder.glob('*.txt'))
    }


baseline = snapshot()
with open(output / 'baseline.csv', 'w', newline='', encoding='utf-8') as f:
    writer = csv.writer(f)
    writer.writerow(['filename', 'sha256', 'timestamp_utc'])
    for name, digest in baseline.items():
        writer.writerow([name, digest, datetime.now(timezone.utc).isoformat()])
(folder / 'normal.txt').write_text('changed content')
(folder / 'remove.txt').unlink()
(folder / 'new.txt').write_text('new')
now = snapshot()
for name in sorted(baseline.keys() | now.keys()):
    if name not in baseline:
        change = 'added'
    elif name not in now:
        change = 'deleted'
    elif baseline[name] != now[name]:
        change = 'changed'
    else:
        change = 'unchanged'
    print(name, change)

# These are inert strings, not executable malware.
patterns = [
    r'eval\(',
    r'base64\.b64decode',
    r'socket\.connect',
    r'exec\(',
    r'import os',
]
for p in folder.glob('*.txt'):
    print(
        'Signature matches',
        p.name,
        [pat for pat in patterns if re.search(pat, p.read_text())],
    )


# Simulate spread among numbered hosts in memory; no network is used.
def simulate(attempts):
    rng = random.Random(42)
    infected = {0}
    counts = [1]
    for _ in range(8):
        infected |= {
            rng.randrange(50) for host in list(infected) for _ in range(attempts)
        }
        counts.append(len(infected))
    return counts


print('Simulation 1 attempt:', simulate(1))
print('Simulation 2 attempts:', simulate(2))
# Flag synthetic connection counts above a simple threshold.
with open(output / 'alerts.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f)
    w.writerow(['host', 'outbound_connections', 'alert'])
    for host, count in [('demo-A', 5), ('demo-B', 75), ('demo-C', 12)]:
        alert = count > 30
        w.writerow([host, count, alert])
        print(host, count, 'ALERT' if alert else 'normal')
