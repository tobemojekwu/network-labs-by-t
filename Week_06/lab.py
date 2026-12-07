import argparse
import hashlib
import ipaddress
import re
from pathlib import Path
import pefile
import yara

parser = argparse.ArgumentParser()
parser.add_argument('sample')
parser.add_argument('--strings-out')
args = parser.parse_args()
p = Path(args.sample)
data = p.read_bytes()
for a in ('md5', 'sha1', 'sha256'):
    print(a, hashlib.new(a, data).hexdigest())
if data:
    changed = bytes([data[0] ^ 1]) + data[1:]
    print('One-byte change SHA256:', hashlib.sha256(changed).hexdigest())
# Extract printable ASCII strings and common UTF-16LE strings for inspection.
strings = [s.decode('ascii') for s in re.findall(rb'[ -~]{4,}', data)]
strings += [s.decode('utf-16le') for s in re.findall(rb'(?:[ -~]\x00){4,}', data)]
print('Extracted strings:', len(strings))
print('First 20 strings:', strings[:20])
if args.strings_out:
    Path(args.strings_out).write_text('\n'.join(strings) + '\n', encoding='utf-8')
    print('Strings saved to:', args.strings_out)
pe = pefile.PE(str(p))
print(
    'Machine:',
    hex(pe.FILE_HEADER.Machine),
    'Sections:',
    pe.FILE_HEADER.NumberOfSections,
)
print(
    'Entry point:',
    hex(pe.OPTIONAL_HEADER.AddressOfEntryPoint),
    'Image base:',
    hex(pe.OPTIONAL_HEADER.ImageBase),
)
for section in pe.sections:
    print(
        'Section:',
        section.Name.rstrip(b'\x00').decode('ascii', errors='replace'),
        'virtual size:',
        section.Misc_VirtualSize,
        'raw size:',
        section.SizeOfRawData,
    )
for entry in getattr(pe, 'DIRECTORY_ENTRY_IMPORT', []):
    print(
        entry.dll.decode(errors='replace'),
        [
            i.name.decode(errors='replace') if i.name else str(i.ordinal)
            for i in entry.imports
        ],
    )
text = '\n'.join(strings)
print('Potential URLs:', sorted(set(re.findall(r'https?://[^\s"<>]+', text)))[:50])
ips = set()
for value in re.findall(r'\b\d{1,3}(?:\.\d{1,3}){3}\b', text):
    try:
        ips.add(str(ipaddress.ip_address(value)))
    except ValueError:
        pass
print('Potential IPs:', sorted(ips)[:50])
rule = yara.compile(source='rule ContainsHTTP { strings: $s = "http" condition: $s }')
print('YARA matches:', rule.match(str(p)))
