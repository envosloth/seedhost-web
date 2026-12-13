from pathlib import Path
from PIL import Image
import sys
root=Path(__file__).resolve().parent
out=Path('C:/Users/angel/AppData/Local/hermes/cache/scratch/SHtake2')
if 'draft' in sys.argv:
 for start in [0,12]:
  sheet=Image.new('RGB',(1440,1080 if not start else 810))
  for j,f in enumerate(sorted(out.glob('still??.png'))[start:start+12]):sheet.paste(Image.open(f).resize((480,270)),(480*(j%3),270*(j//3)))
  sheet.save(out/f'grid{start}.png')
else:
 for i,key in enumerate(['backups','mods','after','host']):
  src=root.parent/f'app{i}.webp';archive=root.parent/'previous-v2'/src.name
  if not archive.exists():archive.write_bytes(src.read_bytes())
  Image.open(root/'plates'/(key+'.png')).convert('RGB').resize((1888,1280),Image.Resampling.LANCZOS).save(src,lossless=True,method=6)
 Image.open(out/'poster.png').resize((1280,720),Image.Resampling.LANCZOS).save(root.parent/'poster.webp',quality=95)