"""companies/T/memo.md -> writeup.docx. Every number that comes from the model is a token {{expr:fmt}}, filled from results.json.
Helpers in expr: V('val','Base'), R('rev','Base','FY30'), K('wacc','Base'), HA('Total revenue','2025-12-31'), HQ(...), REV(i) reverse-DCF column i,
ZN('start') / ZN('more') = buy ranges as text, ZV('start',1) = one zone number (0 from, 1 middle, 2 to), {{BUYZONE}} alone on a line = the standard buy section,
price, shares, mktcap, ev, ttm, T (technicals). Formats: px, m, p, p1, x, n, n1, d."""
import re, json, sys, datetime as dt
from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
from universe import *
CUR={k:v[0] for k,v in MONEY.items()}
def fm(v,f,cur):
    s=CUR[cur]; sg='-' if isinstance(v,(int,float)) and v<0 else ''; a=abs(v) if isinstance(v,(int,float)) else v
    if f=='px': return f'{sg}{s}{a:,.2f}' if a<20 else f'{sg}{s}{a:,.0f}'
    if f=='px2': return f'{sg}{s}{a:,.0f}' if cur in ('JPY','KRW') and a>=100 else f'{sg}{s}{a:,.2f}'
    if f=='r': a=round(a,2) if a<2 else round(a,1) if a<20 else round(a) if a<100 else 5*round(a/5); return f'{sg}{s}{a:,.2f}' if a<20 else f'{sg}{s}{a:,.0f}'  # rounded: for prices that are only estimates
    if f=='m': return f'{sg}{s}{a/1000:,.1f}B' if a>=1000 else f'{sg}{s}{a:,.0f}M' if a>=10 else f'{sg}{s}{a:,.1f}M'
    if f=='p': return f'{v:.0%}'.replace('-0%','0%')
    if f=='pp': return f'{v:+.0%}'
    if f=='p1': return f'{v:.1%}'
    if f=='x': return f'{v:,.1f}x' if v>=0 else 'n/m'
    if f=='n': return f'{v:,.0f}'
    if f=='n1': return f'{v:,.1f}'
    if f=='n2': return f'{v:,.2f}'
    if f=='d': return dt.date.fromisoformat(v).strftime('%-d %B %Y')
    return str(v)
def rng_text(z,cur):
    if z[2]<3: return f'{CUR[cur]}{z[0]:,.2f} to {CUR[cur]}{z[2]:,.2f}'
    k=2 if z[2]<20 else 1 if z[2]<100 else 0 if z[2]<1000 else -1  # three digits, both ends the same way, so the memo and the dashboard agree near an edge
    q=lambda v:f'{CUR[cur]}{round(v,k):,.{max(0,k)}f}'
    return f'{q(z[0])} to {q(z[2])}'
def strict_text(t,r,cur):
    p=ROOT/f'companies/{t}/strict.json'
    if not p.exists(): return ''
    s=json.loads(p.read_text()); q=lambda k:f"{fm(s[k][0],'px',cur)} to {fm(s[k][1],'px',cur)}"
    return f"**A stricter test.** My three cases each move many things together. If I link only the things that really cause each other, the weighted value {'rises' if s['weighted']>r['V']['val']['W'] else 'falls'} from {fm(r['V']['val']['W'],'px',cur)} to {fm(s['weighted'],'px',cur)}. I would then start buying at {q('start')} and buy more at {q('more')}. {s['why']} The truth is probably between the two.\n"
def signal_text(t,r):
    z=r['zone']; g=z['signal'][0]; p=ROOT/f'companies/{t}/event.json'; e=json.loads(p.read_text()) if p.exists() else None
    if g=='Too dear' and e and r['price']<=e['win'][1] and str(dt.date.today())<=e['by']<=str(dt.date.today()+dt.timedelta(days=1096)): return '**watch**, on one dated event only. On price alone it is too dear'
    return f"**{g.lower()}**"+(', a little too dear' if g=='Watch' else '')
def zone_text(t,r,cur):
    z=r['zone']; q=lambda v:fm(v,'r',cur); rg=lambda k:rng_text(z[k],cur); P=lambda k,i,f:fm(z[k][i],f,cur); rnpv='f' not in z; odds='Both ranges count my odds of the big idea. ' if r.get('frontier',{}).get('me') else ''
    o=['## When to buy: two prices, each a range','',f"The signal today is {signal_text(t,r)}. {odds}Start with a small position near fair value. The top of that range still earns at least 7% a year on my numbers. Buy more about 25% lower, once you have checked that nothing broke.",'']
    row=lambda a,b,c,d:f'| {a} | {b} |'+('' if rnpv else f' {c} |')+f' {d} |'
    o+=[row('','Price','EV / sales you pay','Return a year if I am right'),'|---|---|---|'+('' if rnpv else '---|'),row('Today',P('today',0,'px2'),P('today',1,'x'),P('today',2,'p')),
       row('Start buying',rg('start'),P('at_mid',1,'x')+' in the middle',f"{P('at_hi',2,'p')} at the top, {P('at_mid',2,'p')} in the middle"),row('Buy more',rg('more'),P('at_more',1,'x')+' in the middle',P('at_more',2,'p')+' in the middle'),'']
    if rnpv: o+=[r['zone_note'],'']
    else:
        y=r['fyl'][5]; lone=' without the big idea' if odds else ''; o+=[f'| If buyers in {y} pay this many times sales | Low | Mine | High |','|---|---|---|---|']+[f"| {n} | "+' | '.join(P('s'+n,i,'x') for i in range(3))+' |' for n in('Bear','Base','Bull')]+['| Fair value per share | '+' | '.join(q(z['fv'][i]) for i in range(3))+' |','']
        o+=[f"To earn 10% a year from today's price{lone}, buyers in {y} must pay about {P('needs',0,'x')} sales in my base case and proportionally more in the bull. I assume {P('sBase',1,'x')}." if z['need'][0]>1 else f"Today's price earns 10% a year if buyers in {y} pay {P('needs',0,'x')} sales in my base case. I assume {P('sBase',1,'x')}.",'']
    return '\n'.join(o+[strict_text(t,r,cur)])
def fill(t,text):
    r=json.loads((ROOT/f'companies/{t}/data/processed/results.json').read_text()); T=json.loads((ROOT/f'companies/{t}/data/processed/technicals.json').read_text()); cur=U[t][3]
    ns=dict(V=lambda k,n=None:r['V'][k][n] if n else r['V'][k],R=lambda k,n,c:r['rows'][n][k][c],K=lambda k,n='Base':r['rows'][n]['const'][k],HA=lambda k,e:r['hist']['A'][k][e],HQ=lambda k,e:r['hist']['Q'][k][e],REV=lambda i:r['reverse'][i],C=lambda k,w='self':r['comps'][k][w],
        FR=lambda k:r['frontier'][k],ZN=lambda k:rng_text(r['zone'][k],cur),ZV=lambda k,i=1:r['zone'][k][i],price=r['price'],shares=r['shares'],mktcap=r['mktcap'],ev=r['ev'],ttm=r['ttm'],date=r['date'],T=T,verdict=r['verdict'],sum=sum,abs=abs,min=min,max=max)
    text=text.replace('{{BUYZONE}}',zone_text(t,r,cur))
    if '{{HALFN}}' in text: import half; text=text.replace('{{HALFN}}',f"{half.chance(t,r)['chance']:.0%}")  # the number alone
    if '{{HALF}}' in text: import half; text=text.replace('{{HALF}}',half.text(t,r))  # chance of losing half, one sum for all companies
    def sub(z):
        e,f=z[1].rsplit(':',1) if not re.fullmatch(r"ZN\('\w+'\)",z[1].strip()) else (z[1],'s'); v=eval(e,{'__builtins__':{}},ns); return fm(v,f.strip(),cur) if not isinstance(v,str) or f.strip()=='d' else v
    return re.sub(r'\{\{(.+?)\}\}',sub,text)
def shade(c,h):
    p=c._tc.get_or_add_tcPr(); s=OxmlElement('w:shd'); s.set(qn('w:val'),'clear'); s.set(qn('w:color'),'auto'); s.set(qn('w:fill'),h); p.append(s)
def runs(p,text,size=None,color=None):
    for part in re.split(r'(\*\*.+?\*\*|_\(.+?\)_|\[[^\]]+\]\([^)]+\))',text):
        if not part: continue
        lk=re.match(r'\[([^\]]+)\]\(([^)]+)\)',part)
        if lk:
            rid=p.part.relate_to(lk[2],'http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink',is_external=True); h=OxmlElement('w:hyperlink'); h.set(qn('r:id'),rid); x=p.add_run(lk[1]); x.font.color.rgb=RGBColor(0x1F,0x5F,0xBF); x.font.size=Pt(size) if size else None; h.append(x._r); p._p.append(h); continue
        b=part.startswith('**'); i=part.startswith('_('); x=p.add_run(part[2:-2] if b or i else part); x.bold=b or None; x.italic=i or None
        if size: x.font.size=Pt(size)
        if color: x.font.color.rgb=RGBColor.from_string(color)
def build(t):
    d=ROOT/f'companies/{t}'; md=fill(t,(d/'memo.md').read_text()); (d/'data/processed/memo_filled.md').write_text(md)
    D=Document(); s=D.sections[0]; s.page_width=Inches(8.5); s.page_height=Inches(11)
    for k in('left_margin','right_margin'): setattr(s,k,Inches(.95))
    s.top_margin=Inches(.85); s.bottom_margin=Inches(.8)
    st=D.styles['Normal']; st.font.name='Calibri'; st.font.size=Pt(11); st.element.rPr.rFonts.set(qn('w:eastAsia'),'Calibri'); st.paragraph_format.space_after=Pt(6); st.paragraph_format.line_spacing=1.08
    for n,z,b,a in(('Title',21,0,2),('Heading 1',14.5,13,4),('Heading 2',11.5,8,3)):
        h=D.styles[n]; h.font.name='Calibri'; h.font.size=Pt(z); h.font.bold=True; h.font.color.rgb=RGBColor(0x1F,0x38,0x64); h.paragraph_format.space_before=Pt(b); h.paragraph_format.space_after=Pt(a); h.paragraph_format.keep_with_next=True
        rf=h.element.get_or_add_rPr().find(qn('w:rFonts')); 
        if rf is not None:
            for q in list(rf.attrib): del rf.attrib[q]
            for q in('ascii','hAnsi','eastAsia','cs'): rf.set(qn('w:'+q),'Calibri')
    L=md.split('\n'); i=0; cap=None
    while i<len(L):
        x=L[i].rstrip(); i+=1
        if not x.strip() or x.startswith('<!--'): continue
        if x.startswith('# '): D.add_paragraph(x[2:],style='Title')
        elif x.startswith('## '): D.add_heading(x[3:],1)
        elif x.startswith('### '): D.add_heading(x[4:],2)
        elif x.startswith('!['):
            m=re.match(r'!\[(.*?)\]\((.*?)\)(?:\{(.*?)\})?',x); p=D.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER; p.paragraph_format.keep_with_next=True; p.paragraph_format.space_after=Pt(2)
            pic=p.add_run().add_picture(str(d/m[2]),width=Inches(float(m[3] or 6.3))); pic._inline.docPr.set('descr',m[1]); q=D.add_paragraph(); q.alignment=WD_ALIGN_PARAGRAPH.CENTER; runs(q,m[1],9,'666666')
        elif x.startswith('|'):
            R=[x]
            while i<len(L) and L[i].startswith('|'): R.append(L[i].rstrip()); i+=1
            R=[[c.strip() for c in y.strip('|').split('|')] for y in R if not re.match(r'^\|[\s:|-]+\|$',y)]; n=len(R[0]); tb=D.add_table(rows=len(R),cols=n); tb.style='Table Grid'; tb.alignment=1; tb.autofit=False
            ln=[max(len(r[c]) if c<len(r) else 0 for r in R) for c in range(n)]; lw=[max((len(q) for r in R for q in (r[c] if c<len(r) else '').replace('**','').split()),default=4)*.082+.16 for c in range(n)]; rest=max(0,6.55-sum(lw)); w=[min(y,220)**.75 for y in ln]; w=[a+rest*y/sum(w) for a,y in zip(lw,w)]; k=6.55/sum(w); w=[y*k for y in w]
            for b in range(n): tb.columns[b].width=Inches(w[b])  # grid widths: Word and LibreOffice read these
            for a,r in enumerate(R):
                tr=tb.rows[a]._tr.get_or_add_trPr(); cs=OxmlElement('w:cantSplit'); tr.append(cs)
                if a==0: th=OxmlElement('w:tblHeader'); tr.append(th)
                for b in range(n):
                    c=tb.cell(a,b); c.width=Inches(w[b]); p=c.paragraphs[0]; p.paragraph_format.space_after=Pt(1); p.paragraph_format.space_before=Pt(1); p.paragraph_format.line_spacing=1.0; txt=r[b] if b<len(r) else ''
                    runs(p,txt if a else f'**{txt}**' if txt else '',9.5,'FFFFFF' if a==0 else None); 
                    if a==0: shade(c,'1F3864')
                    if b and re.match(r'^[-+(]?(?:(?:US|[AC])?\$|[€£¥₩]|[A-Z]{3} )?[\d.,]+[%xBM)]*$|^n/[am]$',txt.replace('**','')): p.alignment=WD_ALIGN_PARAGRAPH.RIGHT
            sp=D.add_paragraph(); sp.paragraph_format.space_after=Pt(4); sp.paragraph_format.line_spacing=.7
        elif re.match(r'^[-*] ',x): p=D.add_paragraph(style='List Bullet'); p.paragraph_format.space_after=Pt(3); runs(p,x[2:])
        elif re.match(r'^\d+\. ',x):
            # literal numbers keep numbering correct across separate lists
            p=D.add_paragraph(); p.paragraph_format.left_indent=Inches(.3); p.paragraph_format.first_line_indent=Inches(-.25); p.paragraph_format.space_after=Pt(3); runs(p,x)
        elif x.startswith('> '): p=D.add_paragraph(); p.paragraph_format.left_indent=Inches(.15); pr=p._p.get_or_add_pPr(); sh=OxmlElement('w:shd'); sh.set(qn('w:val'),'clear'); sh.set(qn('w:fill'),'E8EEF7'); pr.append(sh); runs(p,x[2:])
        else: runs(D.add_paragraph(),x)
    f=s.footer.paragraphs[0]; runs(f,f'{U[t][0]} ({t}) investment memo. Prices as of the date shown. Research, not personal financial advice.',8,'666666')
    D.core_properties.title=f'{U[t][0]} investment memo'; D.core_properties.author='GrowthStocks research'; D.save(d/'writeup.docx')
if __name__=='__main__':
    for t in sys.argv[1:]: build(t); print('built',t)
