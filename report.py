"""Render two read-only portrait field cards from the actual simulator results."""
from pathlib import Path
from html import escape
import argparse
from quest import read_configuration, simulate


def render(path: Path) -> str:
    config = read_configuration(path)
    cards = []
    for n in (0, 1):
        result = simulate(config, n)
        states = ['done' if i < result.completed else 'stop' if i == result.completed else 'later' for i in range(len(config.quests))]
        rows = ''.join(f'<li class="{s}"><b>{i:02}</b> {escape(q.title)}</li>' for i, (q,s) in enumerate(zip(config.quests,states),1))
        detail = '<br>'.join(escape(x.describe()) for x in result.shortfalls) or 'Badge earned. Egg paperwork complete.'
        cards.append(f'<article><small>ROOKERY / FIELD RECORD</small><h1>{"Returning" if n else "New"} account</h1><p>Starting incubators: {n}</p><ol>{rows}</ol><footer><strong>{"BLOCKED" if result.blocked else "COMPLETE"} · {result.completed}/{len(states)}</strong><br>{detail}</footer></article>')
    return """<!doctype html><meta charset=utf-8><title>Rookery replay</title><style>*{box-sizing:border-box}body{margin:0;background:#173c39;display:flex;gap:24px;padding:20px;font:22px 'Liberation Sans',sans-serif;color:#193932}article{background:#fff6df;width:460px;border-radius:18px;padding:26px;min-height:480px}small{letter-spacing:3px;font-size:14px}h1{font-size:39px;margin:15px 0 0}p{margin:5px 0 20px}ol{padding:0;list-style:none}li{padding:7px;border-bottom:1px solid #b5b4a3}b{color:#48645f;font:17px monospace}li.stop{background:#fac0a4;font-weight:bold}.later{color:#70736a}footer{font-size:18px;line-height:1.5;margin-top:19px}strong{font-size:23px}</style>""" + ''.join(cards)

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('config', type=Path)
    print(render(parser.parse_args().config))
