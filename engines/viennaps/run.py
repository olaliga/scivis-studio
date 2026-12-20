"""Run the reviewed upstream 2D trench example, keeping raw data outside the repo by default."""
import argparse
from hashlib import sha256
from importlib.metadata import version
import json
import os
from pathlib import Path
import platform
import resource
import subprocess
import sys
import time

REVISION = 'f65c1dce102cf4c92769f3bf8a22fb1f6d933abe'
EXPECTED = {
    'trenchDeposition.py': 'e65797e5bc461a3ef421a408a7a62d9440e8bd3e76ac61fdbeda1e2c329e95e2',
    'config.txt': '4ca3385724832c4ceed4abeb2f52a031c5774b58924f72d5a77bdacd53edf8c4',
}


def run(repo, dest):
    revision = subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=repo, text=True).strip()
    if revision != REVISION:
        raise ValueError('Expected ViennaPS v4.7.0 commit '+REVISION)
    versions = {k: version(k) for k in ('ViennaPS', 'ViennaLS')}
    if versions != {'ViennaPS': '4.7.0', 'ViennaLS': '5.10.0'}:
        raise ValueError(f'Check optional requirements.txt: {versions}')
    folder = repo/'examples/trenchDeposition'
    inputs = {k: (folder/k).read_bytes() for k in EXPECTED}
    for name, raw in inputs.items():
        if sha256(raw).hexdigest() != EXPECTED[name]:
            raise ValueError(f'Upstream file differs from reviewed version: {name}')
    dest.mkdir(parents=True, exist_ok=False)
    # Execute only the verified bytes. Ignore the checkout, user site and PYTHONPATH.
    for name, raw in inputs.items():
        (dest/name).write_bytes(raw)
    cmd = ['-I', 'trenchDeposition.py', '-D', '2', 'config.txt']
    report = dict(status='Failed', dataClassification='numerical-simulation',
                  repository='https://github.com/ViennaTools/ViennaPS', revision=revision,
                  inputs=EXPECTED, versions=versions, python=platform.python_version(),
                  platform=sys.platform, arguments=cmd, ompThreads=2, randomSeed=None,
                  model='SingleParticleProcess', units='unspecified model units',
                  boundaries=['reflective', 'infinite'], expertReview='Not Tested')
    start = time.monotonic()
    try:
        with (dest/'run.log').open('w') as log:
            subprocess.run([sys.executable, *cmd], cwd=dest, stdout=log, stderr=subprocess.STDOUT,
                           env=dict(os.environ, OMP_NUM_THREADS='2'), check=True, timeout=180)
        report['hulls'] = {name: sha256((dest/name).read_bytes()).hexdigest()
                           for name in ('initial.vtp', 'final.vtp')}
        if len(set(report['hulls'].values())) != 2 or any(
                not (dest/k).stat().st_size for k in report['hulls']):
            raise ValueError('Missing or identical hulls')
        report['status'] = 'Passed'
    finally:
        report['elapsedSeconds'] = round(time.monotonic()-start, 3)
        if sys.platform == 'linux':
            report['maxChildRssKiB'] = resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss
        (dest/'simulation.json').write_text(json.dumps(report, indent=2)+'\n')
    print(dest/'simulation.json')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('repo', type=Path, help='local ViennaPS v4.7.0 checkout')
    parser.add_argument('dest', type=Path, help='new local directory for research only')
    args = parser.parse_args()
    try:
        run(args.repo, args.dest)
    except (ValueError, OSError, subprocess.SubprocessError) as error:
        parser.error(str(error))
