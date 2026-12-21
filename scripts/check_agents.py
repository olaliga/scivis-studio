"""Check project skill discovery without sending a user prompt or starting a model turn."""
import argparse
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import threading

ROOT = Path(__file__).resolve().parents[1]
NAME = 'scivis-studio'
SKILL = Path('.agents/skills') / NAME
ALIAS = Path('.claude/skills') / NAME


def check_files(root):
    source = root / SKILL / 'SKILL.md'
    lines = source.read_text(encoding='utf-8').splitlines()
    if not lines or lines[0] != '---' or '---' not in lines[1:]:
        raise ValueError('Missing SKILL.md front matter')
    fields = lines[1:lines.index('---', 1)]
    if f'name: {NAME}' not in fields or not any(s.startswith('description: ') and s[13:].strip() for s in fields):
        raise ValueError('Check the skill name and description')
    if not (root / 'AGENTS.md').is_file() or '@AGENTS.md' not in (root / 'CLAUDE.md').read_text().splitlines():
        raise ValueError('CLAUDE.md must import AGENTS.md')
    link = root / ALIAS
    if not link.is_symlink() or Path(os.readlink(link)).is_absolute() or link.resolve() != source.parent.resolve():
        raise ValueError('Claude Code needs the relative directory symlink. See docs/agents.md.')


def codex_skills(root, env):
    # app-server needs stdin to stay open until the response arrives.
    messages = [
        dict(id=1, method='initialize', params=dict(clientInfo=dict(name='scivis', version='1'))),
        dict(method='initialized', params={}),
        dict(id=2, method='skills/list', params=dict(cwds=[str(root)], forceReload=True)),
    ]
    with subprocess.Popen(['codex','app-server'], cwd=root, env=env, text=True,
                          stdin=subprocess.PIPE, stdout=subprocess.PIPE) as proc:
        timer = threading.Timer(20, proc.kill)
        timer.start()
        try:
            for msg in messages:
                print(json.dumps(msg), file=proc.stdin, flush=True)
            for line in proc.stdout:
                reply = json.loads(line)
                if reply.get('id') == 2:
                    return [s for row in reply['result']['data'] for s in row['skills']
                            if s.get('enabled') and s.get('scope') == 'repo']
            raise ValueError('No Codex skills/list reply within the time limit')
        finally:
            timer.cancel()
            proc.terminate()


def probe(client):
    with tempfile.TemporaryDirectory() as tmp:
        home = Path(tmp).resolve()
        root = home / 'project'
        (home / 'codex').mkdir()
        env = dict(PATH=os.environ['PATH'], HOME=str(home), CODEX_HOME=str(home/'codex'),
                   OPENCODE_DISABLE_MODELS_FETCH='1', OPENCODE_DISABLE_AUTOUPDATE='1',
                   OPENCODE_DISABLE_DEFAULT_PLUGINS='1', DISABLE_AUTOUPDATER='1',
                   CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC='1')
        # Only the project instructions and skill are needed for discovery.
        (root / SKILL).mkdir(parents=True)
        shutil.copyfile(ROOT / SKILL / 'SKILL.md', root / SKILL / 'SKILL.md')
        for file in ['CLAUDE.md','AGENTS.md']:
            shutil.copyfile(ROOT / file, root / file)
        (root / ALIAS).parent.mkdir(parents=True)
        (root / ALIAS).symlink_to(os.readlink(ROOT / ALIAS), target_is_directory=True)

        def run(*args, data=''):
            return subprocess.run(args, cwd=root, env=env, text=True, input=data,
                                  stdout=subprocess.PIPE, check=True, timeout=25).stdout

        run('git', 'init', '-q')
        version = run(client, '--version').strip()
        if client == 'claude':
            msg = dict(type='control_request', request_id='discovery', request=dict(subtype='initialize'))
            output = run(client, '-p', '--input-format', 'stream-json', '--output-format',
                         'stream-json', '--verbose', '--no-session-persistence', data=json.dumps(msg)+'\n')
            skills = [cmd for reply in map(json.loads, output.splitlines())
                      if reply.get('type') == 'control_response'
                      for cmd in reply['response']['response']['commands']]
        elif client == 'opencode':
            skills = json.loads(run(client, 'debug', 'skill'))
        else:
            skills = codex_skills(root, env)
        found = [s for s in skills if s.get('name') == NAME]
        if len(found) != 1:
            raise ValueError(f'{version} expected one {NAME} entry, got {len(found)}')
        path = found[0].get('location') or found[0].get('path')
        if path and Path(path).resolve() != root / SKILL / 'SKILL.md':
            raise ValueError('Skill came from outside the test project')
        return version


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--probe', nargs='+', choices=['codex','claude','opencode'],
                        help='Optional local CLI checks. Defaults to project files only.')
    args = parser.parse_args()
    try:
        check_files(ROOT)
    except (ValueError, OSError) as exc:
        print('Failed: project files:', exc, file=sys.stderr)
        return 1
    print('Passed: shared skill and project instructions')
    failed = False
    for client in args.probe or []:
        if not shutil.which(client) or not shutil.which('git'):
            print(f'Blocked: {client} or git missing from PATH')
            failed = True
            continue
        try:
            print(f'Passed: {client} {probe(client)} discovered {NAME}')
        except (OSError, subprocess.SubprocessError, ValueError, KeyError, TypeError) as exc:
            print(f'Failed: {client}: {exc}', file=sys.stderr)
            failed = True
    return int(failed)


if __name__ == '__main__':
    sys.exit(main())
