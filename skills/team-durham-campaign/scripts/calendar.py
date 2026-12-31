"""Initialize an isolated draft. Refuse to overwrite any existing revision."""
import csv,sys
from pathlib import Path
if len(sys.argv)!=2: raise SystemExit("calendar.py NEW_REVISION_DIRECTORY")
root=Path(sys.argv[1])
root.mkdir(parents=True,exist_ok=False)
with (root/'calendar.csv').open('x',newline='',encoding='utf8') as f:
 w=csv.writer(f)
 w.writerow(['day','format','story','buyer problem','source URL','check','approval'])
 for day in range(14):
  key=f'story-{day%7+1:02}'
  if day<7: (root/key).mkdir()
  w.writerow([day+1,'Reel' if day<7 else 'Carousel',key,'','','','Draft'])
