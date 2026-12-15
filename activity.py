import re, urllib.request, pathlib
url='https://github.com/users/Farhad-TK99/contributions'
html=urllib.request.urlopen(url,timeout=30).read().decode()
days=re.findall(r'data-date="([0-9-]+)" id="contribution-day-component-(\d)-(\d+)" data-level="(\d)"',html)
assert len(days)>=350, 'Incomplete calendar'
s='''<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="276" viewBox="0 0 1000 276" font-family="monospace" font-weight="bold" fill="#edf5ff">
<defs><pattern id="grid" width="17" height="17" patternUnits="userSpaceOnUse" x="74" y="62"><rect width="14" height="14" rx="2" fill="#1b2630"/></pattern></defs>
<rect width="1000" height="276" rx="14" fill="#0b1016"/><rect width="1000" height="41" rx="12" fill="#121c24"/>
<text x="20" y="27" fill="#42e4b1">[02]</text><text x="83" y="27">CONTRIBUTION ACTIVITY</text><text x="787" y="27" fill="#93acbc">~/space-shooter</text>
<rect x="74" y="62" width="901" height="119" fill="url(#grid)"/>
<text x="20" y="91" fill="#93acbc" font-size="14">MON<tspan x="20" dy="34">WED</tspan><tspan x="20" dy="34">FRI</tspan></text>'''
for date,row,col,level in days:
 if int(level):
  color=['','#124c43','#18846c','#28c78c','#80ffd0'][int(level)]
  s+=f'<rect x="{74+17*int(col)}" y="{62+17*int(row)}" width="14" height="14" rx="2" fill="{color}"><title>{date}</title></rect>'
s+='''<g fill="#42e4b1"><animateTransform attributeName="transform" type="translate" values="0 0;850 0;0 0" dur="20s" repeatCount="indefinite"/>
<path d="M98 188h6v8h6v7h6v-6h5v20h-8v-5H89v5h-8v-20h5v6h6v-7h6z"/><path fill="#ffbf5b" d="M98 215h6v9h-6z"/>
<rect x="99" y="177" width="4" height="9"><animate attributeName="y" values="177;49" dur="1.2s" repeatCount="indefinite"/></rect></g>
<path stroke="#334450" stroke-dasharray="3 5" d="M20 231H980"/>'''
s+=f'<text x="21" y="258" font-size="15" fill="#42e4b1">ACTIVE DAYS  {sum(int(x[3])>0 for x in days)}</text><text x="703" y="258" font-size="15" fill="#93acbc">{min(days)[0]}  —  {max(days)[0]}</text></svg>'
pathlib.Path('assets/activity.svg').write_text(s)
