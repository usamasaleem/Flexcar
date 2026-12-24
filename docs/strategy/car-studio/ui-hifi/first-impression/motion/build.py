from pathlib import Path
import base64,re,os
os.chdir(Path(__file__).parent)
blocks=[]
for n in [1,3,4,5,6,7,9,10]:
    h=next(Path('../D-final').glob(f'{n:02}-*.html')).read_text()
    css='\n'.join(re.findall(r'<style[^>]*>(.*?)</style>',h,re.S))
    font=re.search('@import[^\\n]+',css)[0].split(');')[0]+');'
    css=css.replace(font,'').replace('html,body',':scope').replace('body{',':scope{')
    body=h.split('<body>')[1].split('</body>')[0]
    blocks.append(f'<style>@scope (#s{n}){{{css}}}</style><section id="s{n}">{body}</section>')
html=Path('shell.html').read_text().replace('/*fonts*/',font).replace('<!--screens-->',''.join(blocks)).replace('/*player*/',Path('player.js').read_text())
for name in set(re.findall(r'\.\./\.\./\.\./img/([\w-]+\.png)',html)):
    data=base64.b64encode((Path('../../../img')/name).read_bytes()).decode()
    html=html.replace('../../../img/'+name,'data:image/png;base64,'+data)
html=html.replace('__AMBIENT__','data:image/png;base64,'+base64.b64encode(Path('../gen/ambient.png').read_bytes()).decode())
Path('../motion.html').write_text(html)
