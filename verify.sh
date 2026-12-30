#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c SHA256SUMS
log=$(mktemp)
trap 'rm -f "$log"' EXIT
lake build Lesson
lake env lean -DwarningAsError=true Lesson.lean | tee "$log"
diff -u axioms.txt "$log"
python3 - "$log" <<'PY'
from pathlib import Path
import re,sys,json
seen=set()
for line in Path('Lesson.lean').read_text().splitlines():
 if line.startswith('namespace '):name=line.split()[1]
 if line.startswith('theorem '):seen.add(name+'.'+line.split()[1])
checked=[]
for line in Path(sys.argv[1]).read_text().splitlines():
 m=re.fullmatch(r"'(\w+\.\w+)' (?:does not depend on any axioms|depends on axioms: \[([^\]]*)\])",line)
 if not m or (m[2] and set(m[2].split(', '))-{'propext','Classical.choice','Quot.sound'}):raise ValueError(line)
 checked.append(m[1])
if set(checked)!=seen or len(checked)!=45 or len(seen)!=45:raise RuntimeError(checked)
for e in json.loads(Path('entries.json').read_text()):
 if sum(k.startswith(e['section']+'.') for k in seen)!=3:raise ValueError(e['section'])
print('45 named exercises audited.')
PY
node test.cjs
python3 check_map.py
