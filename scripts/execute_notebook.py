from pathlib import Path
import nbformat
from nbclient import NotebookClient
p=next((Path(__file__).resolve().parents[1]/'notebooks').glob('*.ipynb'))
nb=nbformat.read(p,as_version=4)
NotebookClient(nb,timeout=180,kernel_name='python3',resources={'metadata':{'path':str(p.parent)}}).execute()
nbformat.write(nb,p)
print('Executed',p)
