"""Check the working texts, their actual local destinations and synthetic replays."""
from hashlib import sha256
from pathlib import Path
import re
import subprocess
import sys

root = Path(__file__).resolve().parents[1]
edition = root / 'editions/0.6.8'
spine = edition / 'TRACE-0.6.8-AI-SPINE-r020.md'
core = edition / 'TRACE-0.6.8-core-r020.md'
manifest = root / 'SHA256SUMS-r020.txt'


def require(condition, message):
    if not condition:
        raise SystemExit(message)


def verify():
    records = {}
    for line in manifest.read_text().splitlines():
        digest, name = line.split('  ', 1)
        path = (root / name).resolve()
        require(path.is_relative_to(root) and path not in records, name)
        require(sha256(path.read_bytes()).hexdigest() == digest, name)
        records[path] = digest
    require(records[core] == '3a1a60979d317eb6be1011ad8caf92d0cc7212d77fa99f870cf428222568bca9', 'Core identity')
    require(records[spine] == '5d2671dfa620177982f05fe4781d4dd93edae10e6ddca132043c62a630d58b4e', 'Spine identity')
    opening = spine.read_text().split('\n\n[Check my own offer]')[0].split('\n\n', 1)[1]
    require(core.read_text() == '# TRACE 0.6.8 · r020\n\n' +
            opening.replace('](#', '](' + spine.name + '#') + '\n', 'Core opening mismatch')
    require(len(core.read_text().replace('\n', '\r\n').encode('utf-8-sig')) == 4095, 'Transport check')
    count = 0
    for path in records:
        if path.suffix != '.md':
            continue
        text = path.read_text()
        ids = re.findall('<a id="([^"]+)"></a>', text)
        require(len(set(ids)) == len(ids), f'duplicate anchor in {path}')
        for item in re.findall(r'\]\((?!https?:)([^)]+)\)', text):
            target, _, fragment = item.partition('#')
            dest = (path.parent / target).resolve() if target else path
            require(dest in records or dest == manifest, f'{path} to {item}')
            if fragment:
                require(f'id="{fragment}"' in dest.read_text(), item)
            count += 1
    print(f'Checked {len(records)} files and {count} local Markdown links.')
    require(__debug__, 'Enable assertions for the example runs.')
    scripts = sorted(p for p in records if p.parent == root / 'examples' and p.suffix == '.py')
    for script in scripts:
        subprocess.run([sys.executable, '-B', str(script)], cwd=root,
                       stdout=subprocess.DEVNULL, check=True)
    sys.path.insert(0, str(root / 'examples'))
    import teams_r017 as teams
    import team_oracle_r017
    team_oracle_r017.compare(teams)
    print(f'{len(scripts)} examples ran. The two team checks agreed on 32,768 layouts.')


if __name__ == '__main__':
    verify()
