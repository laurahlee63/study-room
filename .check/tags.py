import sys,html.parser
class P(html.parser.HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True); self.stack=[]; self.err=[]
        self.void={'br','img','meta','link','hr','input','source','col','area','base','embed','param','track','wbr'}
    def handle_starttag(self,t,a):
        if t not in self.void: self.stack.append((t,self.getpos()))
    def handle_endtag(self,t):
        if t in self.void: return
        if not self.stack: self.err.append(('extra close',t,self.getpos())); return
        if self.stack[-1][0]==t: self.stack.pop()
        else:
            # search
            for i in range(len(self.stack)-1,-1,-1):
                if self.stack[i][0]==t:
                    for x in self.stack[i+1:]: self.err.append(('unclosed',x[0],x[1]))
                    del self.stack[i:]
                    break
            else:
                self.err.append(('stray close',t,self.getpos()))
p=P(); p.feed(open(sys.argv[1],encoding='utf-8').read())
for e in p.err[:20]: print(e)
print('remaining',p.stack[:10], 'errors',len(p.err))
