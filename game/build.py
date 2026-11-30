"""Bundle the local game and its original assets into one offline HTML file."""
import json
from pathlib import Path
here = Path(__file__).resolve().parent
root = here.parent
cases = {p.stem: json.loads(p.read_text()) for p in sorted((root/'cases').glob('*.json'))}
html = (here/'page.html').read_text().replace('/* GAME_STYLE */',(here/'style.css').read_text()).replace('/* GAME_DATA */', json.dumps(cases)).replace('/* GAME_ART */',(here/'art.js').read_text()).replace('/* GAME_LOGIC */',(here/'play.js').read_text())
(root/'Rookery.html').write_text(html)
