"""Collect immutable inputs; run with uv run python collect-evidence.py."""

import hashlib
import json
from pathlib import Path
import subprocess

ROOT = Path('/Users/Reiko/Project/Research/Topic/qed-infrared-scattering')
ATLAS = Path('/Users/Reiko/Project/Research/TopicRef/theoretical-physics--problem-atlas--chimingchang')
OUT = Path(__file__).resolve().parent
UNIT = ROOT / 'research/qed-modified-scattering-adiabatic-limit-2'
DOSSIER = 'research/problems/109-qed-modified-scattering-adiabatic-limit.md'


def git(*args, cwd=ATLAS):
    return subprocess.check_output(['git', *args], cwd=cwd, text=True)


old = git('show', f'c239c9d:{DOSSIER}')
rev = git('show', f'8de03b0:{DOSSIER}')
inp = (UNIT / 'input/109-qed-modified-scattering-adiabatic-limit.md').read_text()
prefix = 'https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/' + git('rev-parse', '8de03b0').strip() + '/research/'
normalized = inp.replace(prefix + 'problems/', '').replace(prefix, '../')
assert rev == normalized, 'Unexpected mathematical input delta'
(OUT / 'atlas-c239c9d.md').write_text(old)
(OUT / 'atlas-8de03b0.md').write_text(rev)
source = UNIT / 'input/arxiv-1906.00940v3/source/ir_problem.tex'
notes = ROOT / 'research/qed-modified-scattering-adiabatic-limit/work/statement-review/rewrite-notes.md'
note_lines = notes.read_text().splitlines()
note_ranges = [(i, i) for i, line in enumerate(note_lines, 1) if 'supported away' in line]
selections = [
    ('Source domain', source.read_text().splitlines(), [(1384, 1408)]),
    ('Source intertwiner and analytic statement', source.read_text().splitlines(),
     [(1242, 1254), (1578, 1608), (1623, 1625), (1636, 1646), (1664, 1668)]),
    ('Atlas before rewrite', old.splitlines(), [(9, 53)]),
    ('Fable revision and authoritative input', rev.splitlines(),
     [(119, 143), (281, 291), (306, 338)]),
    ('Rewrite provenance', note_lines, note_ranges),
]
comparison = '# Exact source comparison\n\nDate: 2026-11-15. Prepared by Lacia for Owner. Line numbers refer to the pinned files, not rendered HTML.\n\n'
for label, lines, ranges in selections:
    comparison += '## ' + label + '\n\n```text\n'
    comparison += ''.join(f'{i + 1}: {lines[i]}\n' for a, b in ranges for i in range(a - 1, b))
    comparison += '```\n\n'
(OUT / 'source-comparison.md').write_text(comparison)
files = [UNIT / 'input/109-qed-modified-scattering-adiabatic-limit.md', source,
         UNIT / 'output/result.md', UNIT / 'work/profile-domain-counterexample.md',
         UNIT / 'work/profile-domain-check.md', notes]
manifest = {
    'date': '2026-11-15',
    'research_commit': git('rev-parse', '6faebdb', cwd=ROOT).strip(),
    'atlas_base': git('rev-parse', '8de03b0').strip(),
    'atlas_previous': git('rev-parse', 'c239c9d').strip(),
    'authoritative_input_matches_atlas_except_link_normalization': True,
    'sha256': {str(p.relative_to(ROOT)): hashlib.sha256(p.read_bytes()).hexdigest() for p in files},
}
(OUT / 'provenance.json').write_text(json.dumps(manifest, indent=2) + '\n')
print('Pinned snapshots and comparison written; input equals 8de03b0 after link normalization.')
