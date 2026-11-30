from pathlib import Path
p=Path(__file__).parent
(p/'index.html').write_text((p/'dashboard.template.html').read_text().replace('__DATA__',(p/'metrics.json').read_text().replace('</','<\\/')))
