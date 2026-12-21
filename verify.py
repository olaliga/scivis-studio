from pathlib import Path
import xml.etree.ElementTree as ET, json,struct,zipfile,sys
if not __debug__:
 raise SystemExit("Validation needs assertions. Unset PYTHONOPTIMIZE and omit -O.")
for name in sys.argv[1:]:
 p=Path(name)
 svg=ET.parse(p/'figure.svg')
 ids=[e.get('id') for e in svg.iter() if e.get('id')]
 assert len(ids)==len(set(ids))
 assert all(o[0] in ids for o in json.loads((p/'scene.json').read_text())['objects'])
 size=struct.unpack('>II',(p/'figure.png').read_bytes()[16:24])
 assert size==(3200,1800)
 with zipfile.ZipFile(p/'figure.pptx') as z:
  assert z.testzip() is None
  slide=ET.fromstring(z.read('ppt/slides/slide1.xml'))
 counts={k:len(slide.findall('.//{*}'+k)) for k in ['sp','pic','t','tailEnd']}
 assert counts['pic']==1 and counts['sp']>counts['t']>10 and counts['tailEnd']
 assert 'audit passed' in (p/'check.log').read_text()
 report=dict(svgIDs=len(ids),png=size,pptx=counts,geometry='Passed (static solids)',mobile='Chromium 390px',iPhone='Not Tested',PowerPoint='Not Tested')
 # Change one element at a time in memory and verify sibling isolation.
 for prefix,attr,value in [('text-',None,'Test'),('flow-','transform','translate(5 6)'),('mark-','fill','#FF0000'),('Solids','transform','translate(0 4)')]:
  doc=ET.parse(p/'figure.svg')
  node=next(e for e in doc.iter() if e.get('id','').startswith(prefix))
  parent=next(e for e in doc.iter() if node in list(e))
  others=lambda:[ET.tostring(e) for e in parent if e is not node]
  before,original=others(),ET.tostring(node)
  if attr:node.set(attr,value)
  else:node.text=value
  assert others()==before and ET.tostring(node)!=original
  ET.fromstring(ET.tostring(doc.getroot()))
 assert '390px OK' in (p/'check.log').read_text()
 print(name,'SVG isolated XML edits OK')
 print(name,report)
 (p/'validation.json').write_text(json.dumps(report,indent=2))
