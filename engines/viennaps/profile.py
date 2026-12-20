"""Convert only the reviewed ViennaPS 4.7.0 2D trench hull topology to SVG."""
import argparse
from collections import Counter, defaultdict
from hashlib import sha256
import json
import math
from pathlib import Path
from xml.etree import ElementTree as ET


def chains(edges):
    """Walk unbranched undirected components without interpolating or dropping edges."""
    adj = defaultdict(set)
    for a, b in edges:
        if a == b or a in adj[b]:
            raise ValueError('Duplicate or zero-length edge')
        adj[a].add(b)
        adj[b].add(a)
    if any(len(v) > 2 for v in adj.values()):
        raise ValueError('Branched boundary')
    while adj:
        start = min((k for k in adj if len(adj[k]) == 1), default=min(adj))
        path = [start]
        while path[-1] in adj:
            a = path[-1]
            b = min(adj[a])
            for u, v in [(a,b),(b,a)]:
                adj[u].remove(v)
                if not adj[u]:
                    del adj[u]
            path.append(b)
        yield path


def rings(materials):
    """Close oxide along the actual upper Si interface, preserving interior void loops."""
    if set(materials) not in ({10}, {10,30}):
        raise ValueError('Unexpected material IDs')
    silicon, = chains(materials[10])
    if silicon[0] != silicon[-1]:
        raise ValueError('Open silicon hull')
    result = {'Si': [silicon]}
    if 30 not in materials:
        return result
    oxide = list(chains(materials[30]))
    surface, = [path for path in oxide if path[0] != path[-1]]
    holes = [path for path in oxide if path[0] == path[-1]]
    # Trace both possible return routes. Exactly one must avoid the bottom boundary.
    cycle = silicon[:-1]
    a = cycle.index(surface[-1])
    rotated = cycle[a:] + cycle[:a]
    b = rotated.index(surface[0])
    routes = (rotated[:b+1], [rotated[0]] + rotated[:b-1:-1])
    floor = min(y for x,y in cycle)
    interface, = [route for route in routes if all(y > floor for x,y in route)]
    result['SiO2'] = [surface + interface[1:], *holes]
    return result


def read_hull(file):
    from vtkmodules.vtkIOXML import vtkXMLPolyDataReader
    reader = vtkXMLPolyDataReader()
    reader.SetFileName(str(file))
    reader.Update()
    mesh = reader.GetOutput()
    ids = mesh.GetCellData().GetArray('MaterialIds')
    count = mesh.GetNumberOfLines()
    if (reader.GetErrorCode() or not count or count != mesh.GetNumberOfCells()
            or ids is None or ids.GetNumberOfTuples() != count):
        raise ValueError('Expected a labelled 2D line mesh')
    materials = defaultdict(list)
    for i in range(count):
        cell = mesh.GetCell(i)
        if cell.GetNumberOfPoints() != 2:
            raise ValueError('Not a line segment')
        edge = []
        for j in range(2):
            x, y, z = mesh.GetPoint(cell.GetPointId(j))
            if z != 0 or not (-5.1 <= x <= 5.1 and -8.5 <= y <= 5.8):
                raise ValueError('Unexpected bounds for the fixed trench example')
            edge.append((x,y))
        materials[ids.GetValue(i)].append(edge)
    result = rings(materials)
    # Every native line must survive, including seams and closed internal cavities.
    for mid, edges in materials.items():
        paths = result[{10:'Si',30:'SiO2'}[mid]]
        drawn = Counter(frozenset(pair) for path in paths for pair in zip(path, path[1:]))
        if Counter(map(frozenset, edges)) - drawn:
            raise ValueError('A native edge was dropped')
    return dict(points=mesh.GetNumberOfPoints(), lines=count, materials=result)


def draw(frames):
    # One shared affine transformation, no resampling. Keep path data in model units.
    svg = ET.Element('svg', {'xmlns':'http://www.w3.org/2000/svg', 'viewBox':'0 0 1320 900',
                             'width':'1320','height':'900','font-family':'Arial, sans-serif'})
    def text(x,y,value,size=21,fill='#183353',weight='400',anchor='start'):
        ET.SubElement(svg,'text',{'x':str(x),'y':str(y),'font-size':str(size),'fill':fill,
                                 'font-weight':weight,'text-anchor':anchor}).text = value
    def rect(x,y,w,h,fill):
        ET.SubElement(svg,'rect',x=str(x),y=str(y),width=str(w),height=str(h),fill=fill)
    rect(0,0,1320,900,'#ffffff')
    text(68,54,'VIENNAPS   /   2D NUMERICAL SIMULATION',18,'#087669','700')
    text(66,110,'Deposition in a silicon trench',46,weight='700')
    rect(955,74,23,23,'#405c80')
    text(990,94,'Si',24)
    rect(1068,74,23,23,'#41c7b2')
    text(1103,94,'SiO₂',24)
    rect(68,138,1184,2,'#cedae6')
    max_error = 0
    for phase, cx, caption in [('initial',365,'Initial trench'), ('final',985,'After deposition')]:
        text(cx,182,caption,26,weight='700',anchor='middle')
        x0 = cx-225
        for y in [-8,-4,0,4]:
            yy = 438-42*y
            rect(x0,yy,450,1,'#d2dfec')
            text(x0-12,yy+6,str(y),18,'#536980',anchor='end')
        group = ET.SubElement(svg, 'g', id=phase, transform=f'translate({cx} 438) scale(42 -42)')
        for material, paths in frames[phase]['materials'].items():
            d = ''
            for pts in paths:
                if pts[0] != pts[-1]:
                    raise ValueError('Would close an unmeasured edge')
                d += 'M' + 'L'.join(f'{x},{y}' for x,y in pts[:-1]) + 'Z'
            element = ET.SubElement(group,'path',{'id':phase+'-'+material,'d':d,
                'fill':'#405c80' if material=='Si' else '#41c7b2','fill-rule':'evenodd',
                'stroke':'#24405a','stroke-width':'0.032','stroke-linejoin':'round'})
            # Parse emitted coordinates back and compare against all original vertices.
            for segment, expected in zip(element.get('d').split('Z')[:-1], paths):
                coords = [tuple(map(float, xy.split(','))) for xy in segment[1:].split('L')]
                if len(coords)+1 != len(expected):
                    raise ValueError('Vertex count mismatch')
                max_error = max(max_error, *(math.dist(a,b) for a,b in zip(coords, expected)))
        for x in [-4,0,4]:
            text(cx+42*x,821,str(x),18,'#536980',anchor='middle')
    text(68,872,'SingleParticleProcess    /    Sticking probability 0.1    /    Process time 5',20)
    text(1252,872,'Both axes in model units',19,'#536980',anchor='end')
    if max_error != 0:
        raise ValueError('Vertex mismatch')
    return ET.tostring(svg, encoding='utf-8', xml_declaration=True), max_error


def convert(source, dest):
    from vtkmodules.vtkCommonCore import vtkVersion
    record = json.loads((source/'simulation.json').read_bytes())
    if record['status'] != 'Passed' or record['versions']['ViennaPS'] != '4.7.0':
        raise ValueError('Expected a completed v4.7.0 simulation')
    frames = {}
    for phase in ('initial','final'):
        file = source/(phase+'.vtp')
        if sha256(file.read_bytes()).hexdigest() != record['hulls'][file.name]:
            raise ValueError('Hull changed: '+file.name)
        frames[phase] = read_hull(file)
    initial = frames['initial']['materials']
    final = frames['final']['materials']
    if set(initial) != {'Si'} or set(final) != {'Si','SiO2'} or initial['Si'] != final['Si']:
        raise ValueError('Unexpected change in substrate or film')
    svg, error = draw(frames)
    result = dict(source=record, vtk=vtkVersion.GetVTKVersion(), frames=frames,
                  maxVertexErrorModelUnits=error, svgSha256=sha256(svg).hexdigest())
    dest.mkdir(parents=True, exist_ok=False)
    (dest/'profile.json').write_text(json.dumps(result, indent=2)+'\n')
    (dest/'figure.svg').write_bytes(svg)
    print(dest/'figure.svg', 'max vertex error:', error)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source', type=Path)
    parser.add_argument('dest', type=Path)
    args = parser.parse_args()
    convert(args.source, args.dest)
