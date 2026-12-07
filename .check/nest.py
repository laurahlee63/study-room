import sys,html.parser
class P(html.parser.HTMLParser):
    def __init__(self):
        super().__init__(); self.stack=[]; self.views=[]; self.hits=[]
    def handle_starttag(self,t,a):
        d=dict(a)
        if t=='div':
            self.stack.append(d.get('id'))
            if d.get('id','').startswith('view-'): self.views.append(d['id'])
        elif t not in ('br','img','meta','link','hr','input'):
            self.stack.append(None)
    def handle_endtag(self,t):
        if t=='div':
            if self.stack: self.stack.pop()
        elif t not in ('br','img','meta','link','hr','input'):
            if self.stack: self.stack.pop()
    def handle_startendtag(self,t,a): pass
p=P()
src=open(sys.argv[1],encoding='utf-8').read()
# track view ancestor by scanning text
import re
cur=None
depth_view=None
# simple approach: split at view starts
parts=re.split(r'(<div id="view-[a-z0-9]+" class="view[^"]*">)',src)
for i,part in enumerate(parts):
    m=re.match(r'<div id="(view-[a-z0-9]+)"',part)
    if m: cur=m.group(1); continue
    for ident in sys.argv[2:]:
        if 'id="%s"'%ident in part:
            print(ident,'-> appears in view',cur)
