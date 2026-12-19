import sys,re
from pathlib import Path
user=sys.argv[1]
assert re.fullmatch('[a-zA-Z0-9-]+',user)
f=Path('README.md')
s=f.read_text()
def section(k,v):
 global s
 a='<!-- '+k+' -->';b='<!-- /'+k+' -->'
 if a not in s:return
 left,right=s.split(a,1)
 if b in right:right=right.split(b,1)[1]
 s=left+a+'\n'+v+'\n'+b+right
section('analytics',f'''## GitHub Analytics

<p align="center">
<img width="53%" src="https://github-readme-stats.vercel.app/api?username={user}&amp;show_icons=true&amp;theme=github_dark&amp;hide_border=true" alt="GitHub statistics">
<img width="44%" src="https://github-readme-stats.vercel.app/api/top-langs/?username={user}&amp;layout=compact&amp;theme=github_dark&amp;hide_border=true" alt="Most used languages">
</p>
<p align="center"><img src="https://streak-stats.demolab.com/?user={user}&amp;theme=github-dark-blue&amp;hide_border=true" alt="GitHub streak"></p>
<p align="center"><a href="https://github.com/{user}">View GitHub activity</a></p>''')
if Path('assets/snake.svg').is_file():section('contributions','![Contribution snake](assets/snake.svg)')
f.write_text(s)
