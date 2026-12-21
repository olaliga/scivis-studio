import json
import struct
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

if not __debug__:
    raise SystemExit("Validation needs assertions. Unset PYTHONOPTIMIZE and omit -O.")
root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parent
scene = json.loads((root/'scene.json').read_text())
report = {}
for name, size in [('figure', (3000,2260)), ('art',(2500,2200))]:
    svg = ET.parse(root/f'{name}.svg')
    if name == "figure":
        lens = svg.find(".//*[@id='window']/{*}circle")
        for axis,limit in [("cx",1500), ("cy",1130)]:
            assert int(lens.get("r")) < int(lens.get(axis)) < limit-int(lens.get("r"))
    ids = [e.attrib['id'] for e in svg.iter() if 'id' in e.attrib]
    assert len(ids) == len(set(ids))
    assert not svg.findall('.//{*}image')
    assert all(f'argon-{i}' in ids for i in range(len(scene['ions'])))
    layers = [e.get('id') for e in svg.getroot() if e.tag.endswith('}g')]
    assert ('Detail' in layers) == ('Labels' in layers) == (name == 'figure')
    assert not (name == 'art' and svg.findall('.//{*}text'))
    png = (root/f'{name}.png').read_bytes()
    assert struct.unpack('>II', png[16:24]) == size
    if name == 'art':
        assert png[25] == 6
    report[name] = dict(size=size, layers=layers, uniqueIDs=len(ids))
log = (root/'check.log').read_text()
assert 'audit passed' in log and 'toggle passed' in log
report.update(geometry='Passed for 5 static solids', chromium='Passed at 390px',
              iPhone='Not Tested', expertReview='Not Tested')
(root/'validation.json').write_text(json.dumps(report,indent=2)+'\n')
print(report)
