"""Inline sections/*.html into src/index.src.html -> index.html. Run: python3 src/build.py"""
from pathlib import Path
root=Path(__file__).resolve().parent.parent
# Move a name here only when its thread says the fragment is finished.
ready={'drill','quiz','mistakes'}
names=[('drill','Calculation drill'),('quiz','Why ratios change'),('mistakes','Spot the mistake')]
t=(root/'src/index.src.html').read_text(); nav=body=''
for i,n in names:
    f=root/f'sections/{i}.html'
    if i in ready and f.exists(): nav+=f'<a href="#{i}">{n}</a>'; body+=f.read_text()+'\n'; print('added',i)
(root/'index.html').write_text(t.replace('<!--NAV-->',nav).replace('<!--SECTIONS-->',body))
