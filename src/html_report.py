from pathlib import Path
from html import escape
def export(path,title,subtitle,figures):
   content=''.join(f'<section>{fig.to_html(full_html=False,include_plotlyjs=True if i==0 else False)}</section>' for i,fig in enumerate(figures))
   page=f'<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{escape(title)}</title><style>body{{font:16px system-ui;color:#142d42;background:#f0f4f7;max-width:1150px;margin:32px auto;padding:0 18px}}h1{{margin-bottom:0}}section{{background:white;border:1px solid #dce4ea;border-radius:12px;margin:18px 0;padding:12px}}p{{line-height:1.5}}</style><h1>{escape(title)}</h1><p>{escape(subtitle)}</p>{content}<footer>Reproducible analytics portfolio · see README and data notes for methodology.</footer></html>'
   Path(path).write_text(page,encoding='utf-8')
