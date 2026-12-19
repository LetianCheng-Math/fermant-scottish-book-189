"""Generate the vector diagrams, typeset the note and add page furniture."""
from pathlib import Path
from io import BytesIO
import subprocess
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor
from pypdf import PdfReader, PdfWriter

HERE = Path(__file__).resolve().parent
TMP = HERE / 'tmp' / 'pdfs'
OUT = HERE / 'output' / 'pdf'
TMP.mkdir(parents=True, exist_ok=True)
OUT.mkdir(parents=True, exist_ok=True)

def figure():
    from math import log
    teal, orange, ink, muted = map(HexColor, ['#0A6068','#AD4624','#152E46','#516777'])
    def box(name, h):
        c = Canvas(str(HERE / (name+'.pdf')), pagesize=(440, h))
        c.setFillColor(HexColor('#F2F6F6'))
        c.roundRect(0,0,440,h,5,fill=1,stroke=0)
        return c
    def label(x,y,s,color=ink,size=9,bold=False):
        c.setFillColor(color)
        c.setFont('Helvetica-Bold' if bold else 'Helvetica',size)
        c.drawCentredString(x,y,s)
    def line(x,y,xx,yy,color=muted,lw=.6):
        c.setStrokeColor(color); c.setLineWidth(lw); c.line(x,y,xx,yy)
    def area(x,y,w,h,color):
        c.setFillColor(HexColor(color)); c.rect(x,y,w,h,stroke=0,fill=1)
    c=box('chains',137)
    x0,x1=51,412
    area(x0,24,x1-x0,90,'#D8EDEB')
    area(x0,87,x1-x0,27,'#E9F0F2')
    births=[24,54,72]
    sides=[(51,74,93,110),(412,396,371,353)]
    for side in sides:
        for j,y in enumerate(births):
            area(min(side[j],side[j+1]),y,abs(side[j+1]-side[j]),114-y,'#F8E3D7')
    for y,t in [(24,'T'),(54,'t2'),(72,'t3'),(87,'T + n'),(97,'S')]:
        label(26,y-3,t,muted,8.4)
        c.setDash(2,2)
        line(x0-5,y,x1+5,y,HexColor('#95ABAF'),.45); c.setDash()
    for side in sides:
        line(side[0],24,side[0],114,ink,1.25)
        for x,y in zip(side[1:],births):
            line(x,y,x,114,orange,1)
            c.setFillColor(orange); c.circle(x,y,2.15,fill=1,stroke=0)
    for i in range(1,12):
        x=110+i*(353-110)/12
        line(x,97,x,114,teal,1)
        c.setFillColor(teal); c.circle(x,97,1.85,fill=1,stroke=0)
    label(231.5,39,'remaining middle',teal,9.5,True)
    label(231.5,122,'further subdivision at S',teal,8.6,True)
    label(231.5,8,'one angular gap on the primary sheet (schematic)   /   log radius increases upwards',muted,8.7)
    c.showPage(); c.save()
    c=box('profile',118)
    base=29; height=59
    line(12,base,428,base,muted)
    area(198,base,44,height,'#D6E7E6')
    line(198,base+height,242,base+height,teal,1.8)
    label(220,base+height+6,'value 1',teal,9,True)
    label(220,51,'initial',ink,8.4)
    label(220,40,'sheet',ink,8.4)
    for sign,gaps in [(-1,[5,6,5,4]),(1,[6,3,6,4])]:
        x=220+sign*22
        for j,gap in enumerate(gaps):
            a=base+height*(1-log(j+1)/log(5))
            b=base+height*(1-log(j+2)/log(5))
            area(min(x,x+sign*gap),base,gap,a-base,'#F8E3D7')
            line(x,a,x+sign*gap,a,orange,1.8)
            x+=sign*gap
            line(x,a,x+sign*36,b,teal,1.8)
            x+=sign*36
        line(x,base,x+sign*11,base,teal,1.3)
        label(220+sign*112,base-12,'left chain' if sign<0 else 'right chain',muted,8.4)
    label(220,5,'angular distance on the joined level circle (schematic)',muted,8.3)
    label(80,99,'flat on primary gaps',orange,8.7,True)
    label(356,99,'linear on new sheets',teal,8.7,True)
    c.showPage(); c.save()

def build():
    figure()
    for _ in range(2):
        cmd=['pdflatex','-interaction=nonstopmode','-halt-on-error',
             '-output-directory='+str(TMP),'-jobname=paper',
             r'\def\decorated{yes}\input{paper.tex}']
        result=subprocess.run(cmd,cwd=HERE,capture_output=True)
        if result.returncode:
            print(result.stdout.decode(errors='replace')[-1050:])
            result.check_returncode()
    log=(TMP/'paper.log').read_text(encoding='utf8',errors='replace')
    print('\n'.join(x for x in log.splitlines() if 'Warning' in x or 'Overfull' in x or 'Output written' in x))
    reader=PdfReader(TMP/'paper.pdf')
    writer=PdfWriter(clone_from=reader)
    for i,p in enumerate(writer.pages):
        w,h=map(float,(p.mediabox.width,p.mediabox.height))
        buf=BytesIO()
        c=Canvas(buf,pagesize=(w,h))
        c.setFillColor(HexColor('#16555A'))
        c.setFont('Helvetica-Bold',8.2)
        c.drawString(74,h-43,'THE SCOTTISH BOOK     /     189')
        c.setFont('Helvetica',9)
        c.drawRightString(w-74,h-43,'Thin principal stars of entire functions')
        c.setStrokeColor(HexColor('#A9BCBF'))
        c.setLineWidth(.45)
        c.line(74,h-53,w-74,h-53)
        c.drawCentredString(w/2,38,f'{i+1}    /    {len(writer.pages)}')
        c.showPage()
        c.save()
        buf.seek(0)
        p.merge_page(PdfReader(buf).pages[0])
    writer.write(OUT/'Fermant189.pdf')

if __name__=='__main__':
    build()
