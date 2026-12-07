import re,sys
path=sys.argv[1]; view=sys.argv[2] if len(sys.argv)>2 else None
s=open(path,encoding='utf-8').read()
if view:
    a=s.index('id="%s"'%view)
    nxt=s.find('<div id="view-',a+10)
    sec=s[a:nxt if nxt>0 else len(s)]
else: sec=s
CIRC='①②③④⑤'
items=re.findall(r'<div class="q-item" data-ans="(\d)">(.*?)(?=<div class="q-item"|</div>\s*</section>|</div>\s*</div>\s*<section|</div>\s*<section|<div class="foot-nav">|\Z)',sec,re.S)
bad=[]
tot=0
for ans,body in items:
    tot+=1
    qnum=re.search(r'class="q-num">(.*?)</div>',body)
    qnum=qnum.group(1) if qnum else '?'
    btns=re.findall(r'class="choice-btn" data-idx="(\d)"',body)
    exp=re.search(r'<div class="q-exp">(.*?)</div>',body,re.S)
    e=exp.group(1) if exp else ''
    m=re.search(r'정답\s*([①-⑤])',e)
    if m:
        idx=CIRC.index(m.group(1))
        if idx!=int(ans): bad.append((qnum,'data-ans=%s but exp says %s'%(ans,m.group(1))))
    else:
        # quizzes without explanation (worksheet) - ok
        pass
    if btns and len(btns)!=5 and len(btns)!=4:
        bad.append((qnum,'choices=%d'%len(btns)))
    if btns and [int(x) for x in btns]!=list(range(len(btns))):
        bad.append((qnum,'choice idx not sequential'))
print('view',view,'items',tot)
for b in bad: print('MISMATCH',b)
