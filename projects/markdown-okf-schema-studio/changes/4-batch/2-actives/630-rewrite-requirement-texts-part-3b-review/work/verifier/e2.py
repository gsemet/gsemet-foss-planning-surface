import re,glob,sys
fs=sorted(glob.glob('strs/review/S*.md')+glob.glob('swrs/review/S*.md'))
def fm(t):
    m=re.match(r'---\n(.*?)\n---\n(.*)',t,re.S); return m.group(1),m.group(2)
def field(f,k):
    m=re.search(r'^'+k+r': (.*(?:\n  .*)*)',f,re.M)
    if not m: return None
    v=m.group(1)
    v=re.sub(r'\n\s+',' ',v).strip()
    if v.startswith('>') or v.startswith('|'): v=v[1:].strip()
    return v.strip('"\'')
bad=[]
for p in fs:
    t=open(p,encoding='utf8').read(); f,b=fm(t)
    sw=p.startswith('swrs'); title=field(f,'title'); desc=field(f,'description')
    id_=p.split('/')[-1][:-3]
    def B(m): bad.append((id_,m))
    if sw:
        if not any(s in desc for s in ['Markdown OKF Studio SHALL','the page SHALL','the host SHALL']): B('subject: '+desc[:80])
        if 'the page SHALL' in desc or 'the host SHALL' in desc: print('NOTE page/host',id_,desc[:100])
        if re.search(r'^### Scenario S\d+:',b,re.M): B('scenario no kind')
        if '### Use case diagram' in b: B('ucd')
        if '### Rationale' in b: B('rationale')
        i=b.find('### Verification notes')
        if i<0: B('no verification notes')
        for h in ['### Known issues','### Related requirements']:
            j=b.find(h)
            if j>=0 and i>=0 and j<i: B(h+' before VN')
        if '<!--' in b[i:] if i>=0 else False: B('template comment')
        m=re.search(r'### Normative behavior\n+(.*?)\n+###',b,re.S)
        nb=re.sub(r'\s+',' ',m.group(1)).strip() if m else None
        if nb!=desc: B('desc!=NB: %r vs %r'%(desc[:60],(nb or '')[:60]))
    else:
        un=field(f,'user_need')
        if not re.match(r'(A|An) (reviewer|writer|agent|reader|host application developer) needs .* so that ',un or ''): B('user_need: '+str(un))
        if re.search(r'\b(I|me|my|we|our|My|We|Our)\b',un or ''): B('first person un')
        m=re.search(r'### Preserved stakeholder intent(.*?)\n###',b,re.S)
        if m and re.search(r'\b(I|me|my|we|our)\b',m.group(1),re.I): B('first person intent: '+m.group(1)[:80])
        order=[b.find(h) for h in ['### Normative behavior','### Preserved stakeholder intent','### Rationale and constraints','### Use case diagram','### Main paths']]
        if -1 in order or order!=sorted(order): B('order %s'%order)
        m=re.search(r'### Normative behavior\n+(.*?)\n+###',b,re.S)
        nb=re.sub(r'\s+',' ',m.group(1)).strip() if m else None
        if nb!=desc: B('desc!=NB: %r vs %r'%(desc[:60],(nb or '')[:60]))
        if 'Markdown OKF Studio SHALL' not in desc: B('strs subject '+desc[:60])
    h=re.search(r'^## (.*)$',b,re.M).group(1).strip()
    if h!=title: B('title!=heading %r %r'%(title,h))
    if re.search(r'`|\bmarkdownOkfSchemaStudio\.|\bpreview\.[a-z]|showComments|showIncomingChanges|\bpreview[A-Z]\w+|data-',(title or '')+' '+(desc or '')): B('detail in title/desc: %s | %s'%(title,desc))
print(len(fs),'files'); 
for x in bad: print(x)
