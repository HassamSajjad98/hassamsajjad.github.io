import csv,json
from pathlib import Path
p=Path(__file__).parent
with (p/'stations.csv').open() as f: s=list(csv.DictReader(f))
(p/'index.html').write_text((p/'dashboard.template.html').read_text().replace('__DATA__',(p/'metrics.json').read_text()).replace('__STATIONS__',json.dumps(s)))
