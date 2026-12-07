import re, io
parts=[open('mdeet-ch4-part%s.html'%x,encoding='utf-8').read() for x in 'ABCDE']
body=''.join(parts)
CIRC='①②③④⑤'
# collect check items with labels
items=[]
for m in re.finditer(r'<div class="q-item" data-ans="(\d)">\s*<div class="q-num">(확인 [^<]+)</div>',body):
    items.append((m.group(2),int(m.group(1))))
primer=[(l,a) for l,a in items if l.startswith('확인 0-')]
concept=[(l,a) for l,a in items if not l.startswith('확인 0-')]
print('primer',len(primer),'concept',len(concept))
def table(rows):
    out=['<div class="tbl-wrap">','  <table>','    <thead><tr>'+''.join(['<th class="c">번호</th><th class="c">정답</th>']*6)+'</tr></thead>','    <tbody>']
    for i in range(0,len(rows),6):
        chunk=rows[i:i+6]
        cells=''.join('<td class="c">%s</td><td class="c">%s</td>'%(re.sub(r'^확인 ','',l),CIRC[a]) for l,a in chunk)
        while len(chunk)<6:
            cells+='<td class="c">—</td><td class="c">—</td>'; chunk=chunk+[('','')]
        out.append('      <tr>'+cells+'</tr>')
    out+=['    </tbody>','  </table>','</div>']
    return '\n        '.join(out)
body=body.replace('{{T0}}',table(primer)).replace('{{T1}}',table(concept))
# assemble
src=open('mdeet.html',encoding='utf-8').read()
start=src.index('  <div id="view-ch04" class="view">')
end=src.index('  <!-- ================= 5장 레슨 뷰 ================= -->')
new=src[:start]+body.rstrip()+'\n'+src[end:]
open('mdeet.html','w',encoding='utf-8').write(new)
print('chars',len(src),'->',len(new))
