"""Lokaler PDF-Export. Keine Netzaufrufe. Python 3.9+ und ReportLab."""
import sys, json, math, io
from datetime import datetime, timedelta
from pathlib import Path
from urllib.parse import urlsplit
from xml.sax.saxutils import escape

from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib.colors import HexColor
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.utils import ImageReader
from reportlab.platypus import Paragraph

W,H=A4
L=42
R=W-L
navy='#143149'
teal='#006B67'
orange='#A3420B'
muted='#465E70'
light='#EDF5F5'
palette=(teal,'#4751A3','#A3420B','#854A78','#2C6692','#527027','#8C3038','#654C32')
styles={'Messung':[], 'Modellhistorie':[1,3], 'Prognose':[6,3]}

class Overflow(ValueError):
    pass

def space(ok):
    if not ok:
        raise Overflow('Seitenüberlauf. Block kürzen oder aufteilen.')

def check(ok,why):
    if not ok:
        raise ValueError(why)

def label(c,x,y,s,size=10,color=muted,bold=False,right=False):
    c.setFillColor(HexColor(color))
    c.setFont('Helvetica-Bold' if bold else 'Helvetica',size)
    (c.drawRightString if right else c.drawString)(x,y,str(s))

def paragraph(c,y,s,size=12,color=navy,bold=False,link=None,left=L):
    check(isinstance(s,str) and s.strip(),'Text fehlt')
    s=s.replace('−','-').replace('→','->').replace(' ',' ')
    s.encode('cp1252')
    p=Paragraph(escape(s).replace('\n','<br/>'),ParagraphStyle('text',
        fontName='Helvetica-Bold' if bold else 'Helvetica',fontSize=size,
        leading=size*1.32,textColor=HexColor(color)))
    h=p.wrap(R-left,1000)[1]
    space(y-h>=54)
    p.drawOn(c,left,y-h)
    if link:
        u=urlsplit(link)
        check(u.scheme in ('http','https') and u.hostname and not u.username and not u.password,'Link prüfen')
        c.linkURL(link,(left,y-h,R,y),relative=0,thickness=0)
    return y-h-(6 if link else 8)

def value_ticks(values):
    low=min(0,min(values))
    high=max(0,max(values))
    if low==high:
        return range(0,6,5)
    factor=1
    while True:
        for base in (5,10,20):
            step=base*factor
            first,last=math.floor(low/step),math.ceil(high/step)
            if last-first<=6:
                return range(first*step,(last+1)*step,step)
        factor*=10

def time_grid(c,a,z,x0,x1,bottom):
    span=z-a
    half_day=timedelta(hours=12)
    half_width=(x1-x0)*(half_day/span)
    compact=span<timedelta(days=1) or half_width<15
    tick=a.replace(hour=0,minute=0,second=0,microsecond=0)
    c.saveState()
    while tick<=z:
        if tick>=a:
            x=x0+(x1-x0)*((tick-a)/span)
            midnight=tick.hour==0
            c.setStrokeColor(HexColor('#8297A5' if midnight else '#AEBEC8'))
            c.setLineWidth(1 if midnight else .7)
            c.setDash([] if midnight else [3,3])
            c.line(x,bottom,x,bottom+112)
            if span<timedelta(days=1) or half_width>=28 or (midnight and not compact):
                text=tick.strftime('%H:%M')
                label(c,x-11,bottom-12,text,9,navy if midnight else muted,midnight)
            if midnight and not compact:
                label(c,x-12,bottom-24,tick.strftime('%d.%m.'),9,navy,True)
        tick+=half_day
    if compact:
        for i in range(5):
            tick=a+span*(i/4)
            label(c,x0+(x1-x0)*i/4-25,bottom-24,tick.strftime('%d.%m. %H:%M'),9)
    c.restoreState()

def series_key(row):
    return row.get('station_id',row['name'])

def chart_scales(blocks):
    colors={}
    groups={}
    for b in blocks:
        for row in b.get('series',[b] if 'intervals' in b and 'station_id' in b else []):
            key=row['station_id'] if 'intervals' in b else series_key(row)
            if key not in colors:
                check(len(colors)<len(palette),'Zu viele unterschiedliche Diagrammstationen')
                colors[key]=palette[len(colors)]
            if 'scale_group' in b and 'series' in b:
                unit,values=groups.setdefault(b['scale_group'],(b['unit'],[]))
                check(unit==b['unit'],'Unterschiedliche Einheiten in einer Achsengruppe')
                values.extend(v for _,v in row['data'] if v is not None)
    return colors,groups

def chart(c,y,b,colors,groups):
    y=paragraph(c,y,b['title']+'  ('+b['unit']+')',13,navy,True)
    y=paragraph(c,y,b['context'],10)
    rows=b['series']
    check(1<=len(rows)<=3,'Ein bis drei Reihen pro Grafik')
    pts=[]
    values=[]
    for row in rows:
        last=None
        count=0
        for stamp,val in row['data']:
            t=datetime.fromisoformat(stamp.replace('Z','+00:00'))
            check(t.tzinfo is not None,'UTC-Offset fehlt')
            ts=t.timestamp()
            check(last is None or ts>last,'Zeitfolge prüfen')
            last=ts
            pts.append(t)
            if val is not None:
                check(type(val) in (float,int) and math.isfinite(val),'Messwert prüfen')
                values.append(val)
                count+=1
        check(count>=2,'Einzelwerte als Text ausgeben')
        check(row['step_min']>0 and row['kind'] in styles,'Intervall oder Typ prüfen')
    a=min(pts,key=lambda t:t.timestamp())
    z=max(pts,key=lambda t:t.timestamp())
    check(all(t.utcoffset()==a.utcoffset() for t in pts),'Bei Zeitumstellung alle Reihen in UTC darstellen')
    if 'scale_group' in b:
        values=groups[b['scale_group']][1]
        check(all(type(v) in (int,float) and math.isfinite(v) for v in values),'Wert der Achsengruppe prüfen')
    ticks=value_ticks(values)
    low,high=ticks[0],ticks[-1]
    x0=L+58
    x1=R-30
    bottom=y-124
    space(bottom>100)
    def axis(v):
        return bottom+112*(v-low)/(high-low)
    c.saveState()
    forecast_times=[datetime.fromisoformat(t.replace('Z','+00:00'))
                    for row in rows if row['kind']=='Prognose' for t,_ in row['data']]
    if forecast_times:
        start=x0+(x1-x0)*((min(forecast_times)-a)/(z-a))
        end=x0+(x1-x0)*((max(forecast_times)-a)/(z-a))
        c.setFillColor(HexColor('#FFF1DD'))
        c.rect(start,bottom,end-start,112,stroke=0,fill=1)
    time_grid(c,a,z,x0,x1,bottom)
    for val in ticks:
        yy=axis(val)
        c.setStrokeColor(HexColor(orange if val==0 else '#CAD9DF'))
        c.setLineWidth(1.3 if val==0 else .6)
        c.line(x0,yy,x1,yy)
        label(c,x0-9,yy-4,val,11,orange if val==0 else navy,True,True)
    lx,ly=L,bottom-40
    for row in rows:
        col=colors[series_key(row)]
        c.setStrokeColor(HexColor(col))
        c.setFillColor(HexColor(col))
        c.setLineWidth(1.7)
        c.setDash(styles[row['kind']])
        prev=None
        for stamp,v in row['data']:
            if v is None:
                prev=None
                continue
            t=datetime.fromisoformat(stamp.replace('Z','+00:00'))
            x=x0+(x1-x0)*((t-a)/(z-a))
            yy=axis(v)
            if prev and (t-prev[0]).total_seconds()<=60*row['step_min']:
                c.line(prev[1],prev[2],x,yy)
            c.circle(x,yy,1.35,fill=1,stroke=0)
            prev=(t,x,yy)
        legend=row['kind']+' · '+row['name']
        legend.encode('cp1252')
        width=c.stringWidth(legend,'Helvetica-Bold',10)+25
        check(width<=R-L,'Legende kürzen')
        if lx+width>R:
            lx,ly=L,ly-14
        c.line(lx,ly+3,lx+20,ly+3)
        label(c,lx+25,ly,legend,10,col,True)
        lx+=width+14
    c.restoreState()
    return paragraph(c,ly-8,b['caption'],11)

def station_labels(c,b,left,top,width,height,scale):
    stations=b['stations']
    check(stations,'Stationen fehlen')
    times=[s.get('time','').strip() for s in stations if s.get('role','station')=='station']
    check(all(times) or not any(times),'Messzeiten für alle Kartenpunkte angeben')
    bar=b['scale_px']*scale
    check(b['scale_label'].strip(),'Maßstabsangabe fehlt')
    extra=max(60,c.stringWidth(b['scale_label'],'Helvetica-Bold',9)+38)
    check(0<bar<width-extra-5,'Kartenmaßstab prüfen')
    bottom=top-height
    key=(left+width-bar-extra-5,bottom+5,bar+extra,21)
    boxes=[key]
    points=[]
    labels=[]
    def position(pixel):
        x,y=pixel
        return left+x*scale,top-y*scale
    for station in stations:
        time=station.get('time','').strip()
        role=station.get('role','station')
        check(role in ('station','start','target'),'Unbekannte Kartenrolle')
        x,y=position(station['point'])
        check(left+4<=x<=left+width-4 and bottom+4<=y<=top-4,'Messpunkt außerhalb der Karte')
        check(all(math.hypot(x-px,y-py)>=8 for px,py in points),'Überlappende Kartenpunkte')
        points.append((x,y))
        name=station['name'].strip()
        if 'hs_cm' in station:
            hs=station['hs_cm']
            check(role=='station' and 'value' not in station and type(hs) in (int,float)
                  and math.isfinite(hs) and hs>=0,'Gemessene Schneehöhe prüfen')
            value=str(hs).replace('.',',')+' cm'
        else:
            value=station.get('value','').strip()
        check(name and value,'Name oder Stationswert fehlt')
        check(role!='station' or 'height_m' in station,'Stationshöhe fehlt')
        detail=(f"{station['height_m']} m | " if 'height_m' in station else '')+value
        if time:
            detail+=' | '+time
        (name+detail).encode('cp1252')
        w=max(88,c.stringWidth(name,'Helvetica-Bold',10)+8,c.stringWidth(detail,'Helvetica',9)+8)
        bx,by=position(station['box'])
        by-=26
        check(left<=bx and bx+w<=left+width and bottom<=by and by+26<=top,
              f'Beschriftung außerhalb der Karte: {name}')
        check(all(bx+w<l or bx>l+size or by+26<base or by>base+h for l,base,size,h in boxes),
              f'Überlappende Kartenbeschriftung: {name}')
        boxes.append((bx,by,w,26))
        labels.append((name,detail,teal if role=='station' else orange))
    c.saveState()
    c.setStrokeColor(HexColor(teal))
    c.setLineWidth(.9)
    for (x,y),(bx,by,w,h),(_,_,color) in zip(points,boxes[1:],labels):
        c.setStrokeColor(HexColor(color))
        check(all(x<l-4 or x>l+size+4 or y<base-4 or y>base+hh+4 for l,base,size,hh in boxes),
              'Beschriftung verdeckt Messpunkt')
        end_x,end_y=max(bx,min(x,bx+w)),max(by,min(y,by+h))
        dx,dy=end_x-x,end_y-y
        for px,py in points:
            if (px,py)==(x,y):
                continue
            t=max(0,min(1,((px-x)*dx+(py-y)*dy)/(dx*dx+dy*dy)))
            check(math.hypot(x+t*dx-px,y+t*dy-py)>4,'Verbindungslinie verdeckt Kartenpunkt')
        c.line(x,y,end_x,end_y)
    for (bx,by,w,h),(name,detail,color) in zip(boxes[1:],labels):
        c.setStrokeColor(HexColor(color))
        c.setFillColor(HexColor('#FFFFFF'))
        c.roundRect(bx,by,w,h,2,fill=1,stroke=1)
        label(c,bx+4,by+15,name,10,navy,True)
        label(c,bx+4,by+4,detail,9,color)
    c.setStrokeColor(HexColor('#FFFFFF'))
    c.setLineWidth(1.3)
    for (x,y),(_,_,color) in zip(points,labels):
        c.setFillColor(HexColor(color))
        c.circle(x,y,3.6,fill=1,stroke=1)
    x,y,w,h=key
    c.setFillColor(HexColor('#FFFFFF'))
    c.rect(x,y,w,h,fill=1,stroke=0)
    c.setStrokeColor(HexColor(navy))
    c.setLineWidth(2)
    c.line(x+6,y+10,x+6+bar,y+10)
    label(c,x+bar+10,y+7,b['scale_label'],9,navy,True)
    label(c,x+w-19,y+7,'N',9,navy,True)
    c.setLineWidth(1)
    c.line(x+w-7,y+5,x+w-7,y+16)
    for dx in (-2,2):
        c.line(x+w-7,y+16,x+w-7+dx,y+12)
    c.restoreState()

def map_block(c,y,b):
    synoptic='synoptic_map' in b
    path=Path(b['synoptic_map' if synoptic else 'station_map'])
    check(path.is_file() and path.suffix.lower() in ('.png','.jpg','.jpeg'),'Lokale Karte fehlt')
    image=ImageReader(str(path))
    width,height=image.getSize()
    scale=min((R-L)/width,(380 if synoptic else 300)/height)
    y=paragraph(c,y,b['title'],13,navy,True)
    if synoptic:
        y=paragraph(c,y,' · '.join(b[k] for k in ('valid','provider','license')),10,teal,True,b['url'])
    y-=height*scale
    space(y>=80)
    left=(W-width*scale)/2
    c.drawImage(image,left,y,width*scale,height*scale)
    if not synoptic and 'stations' in b:
        station_labels(c,b,left,y+height*scale,width*scale,height*scale,scale)
    return paragraph(c,y-6,b['caption'],10)

def rose(c,y,b):
    directions=('N','NO','O','SO','S','SW','W','NW')
    sectors=b['sectors']
    check(isinstance(sectors,list) and sectors and all(s in directions for s in sectors)
          and len(set(sectors))==len(sectors),'Expositionen im Original prüfen')
    y=paragraph(c,y,b['title'],13,navy,True)
    y=paragraph(c,y,b['context'],10)
    space(y>=180)
    x,cy=L+62,y-58
    c.saveState()
    c.setStrokeColor(HexColor(muted))
    for i,direction in enumerate(directions):
        angle=90-i*45
        c.setFillColor(HexColor(orange if direction in sectors else light))
        c.wedge(x-40,cy-40,x+40,cy+40,angle-22.5,45,fill=1)
        rad=math.radians(angle)
        label(c,x+52*math.cos(rad)-len(direction)*3,cy+52*math.sin(rad)-3,direction,9,navy,True)
    c.restoreState()
    label(c,L+136,y-16,'Expositionen: '+', '.join(s for s in directions if s in sectors),11,orange,True)
    return min(y-126,paragraph(c,y-25,b['caption'],11,left=L+136))

def snowfall(c,y,b,colors):
    rows=b['intervals']
    check(1<=len(rows)<=7,'Ein bis sieben Neuschneeintervalle')
    values=[]
    previous=None
    for start,end,value in rows:
        a,z=(datetime.fromisoformat(s.replace('Z','+00:00')) for s in (start,end))
        check(a.tzinfo and z.tzinfo and a<z and (previous is None or previous<=a),
              'Zeitfolge oder Überlappung der Neuschneeintervalle prüfen')
        if previous is None:
            offset=a.utcoffset()
            duration=z-a
        check(a.utcoffset()==z.utcoffset()==offset and z-a==duration,
              'Einheitliche Zeitzone und Intervalldauer erforderlich')
        check(value is None or (type(value) in (float,int) and math.isfinite(value) and value>=0),
              'Neuschnee in cm prüfen')
        values.append((a,z,value))
        previous=z
    known=[v for _,_,v in values if v is not None]
    check(known,'Keine belegte Neuschneemenge')
    y=paragraph(c,y,'Neuschnee (cm)',13,navy,True)
    y=paragraph(c,y,b['context'],10)
    space(y-19*len(rows)-20>=60)
    ticks=value_ticks(known)
    scale=290/ticks[-1]
    c.saveState()
    for val in ticks:
        x=L+152+val*scale
        c.setStrokeColor(HexColor(orange if val==0 else '#CAD9DF'))
        c.line(x,y-18,x,y-20-19*len(rows))
        label(c,x-c.stringWidth(str(val),'Helvetica-Bold',10)/2,y-12,val,10,orange if val==0 else navy,True)
    c.restoreState()
    y-=20
    for a,z,v in values:
        y-=19
        label(c,L,y,a.strftime('%d.%m. %H:%M')+' – '+z.strftime('%d.%m. %H:%M'),9)
        if v is not None:
            c.setFillColor(HexColor(colors.get(b.get('station_id'),teal)))
            c.rect(L+152,y-1,scale*v,9,stroke=0,fill=1)
        label(c,R,y,'k. A.' if v is None else f'{v:g}'.replace('.',','),10,navy,True,True)
    return paragraph(c,y-12,b['caption'],11)

def block(c,y,b,scales):
    if 'station_map' in b or 'synoptic_map' in b:
        return map_block(c,y,b)
    if 'sectors' in b:
        return rose(c,y,b)
    if 'intervals' in b:
        return snowfall(c,y,b,scales[0])
    if 'series' in b:
        return chart(c,y-5,b,*scales)
    if 'url' in b:
        return paragraph(c,y,b['text'],10,teal,True,b['url'])
    if 'heading' in b:
        return paragraph(c,y-5,b['heading'],14,teal,True)
    if 'lead' in b:
        return paragraph(c,y,b['lead'],13,navy,True)
    return paragraph(c,y,b['text'],11.5)

def header(c,d,title,first):
    y=paragraph(c,H-61,d['area']+'  |  '+d['target'],11,muted,True)
    y=paragraph(c,y,title,21,navy,True)
    if first:
        y=paragraph(c,y,d['question'],10,muted)
    return y

chapters=(('weather','Großwetterlage und Entwicklung'),
          ('history','Region und Messgeschichte'),
          ('activity','Praktische Auswirkungen'),
          ('hazards','Objektive Gefahren'),
          ('comparison','Vergleich'),
          ('conclusion','Fazit'),
          ('sources','Quellen und Datenstand'))

def layout(d):
    overview=[{'lead':d['summary']},{'heading':'Auf einen Blick'}]
    check(d['factors'],'Zusammenfassung fehlt')
    overview.extend({'text':s} for s in d['factors'])
    if 'map' in d:
        check('station_map' in d['map'] and d['map'].get('stations'),'Beschriftete Stationskarte fehlt')
        overview.append(d['map'])
    else:
        overview.append({'text':d['map_note']})
    pages=[{'title':d['activity_name'],'blocks':overview}]
    body=[]
    for key,title in chapters:
        if key in ('comparison','conclusion') and key not in d:
            continue
        rows=d[key]
        check(isinstance(rows,list) and rows,'Inhalt fehlt: '+key)
        if key=='weather' and 'synoptic_note' in d and not any('synoptic_map' in b for b in rows):
            rows=[*rows,{'text':d['synoptic_note']}]
        if key=='sources':
            check(any(b.get('url') for b in rows),'Quellenlink fehlt')
        body.extend([{'heading':title},*rows])
    scales=chart_scales(body)
    probe=Canvas(io.BytesIO(),pagesize=A4)
    title=d['activity_name']
    start=header(probe,d,title,False)
    source_start=len(body)-len(d['sources'])-1
    source_height=sum(start-block(probe,start,b,scales) for b in body[source_start:])
    y=start
    current=[]
    pending=[]
    for index,b in enumerate(body):
        if index==source_start and current and y-46<source_height<=start-46:
            pages.append({'title':title,'blocks':current})
            current=[]
            y=start
        pending.append(b)
        if 'heading' in b:
            continue
        try:
            for item in pending:
                y=block(probe,y,item,scales)
        except Overflow:
            space(current)
            pages.append({'title':title,'blocks':current})
            current=[]
            y=start
            for item in pending:
                y=block(probe,y,item,scales)
        current.extend(pending)
        pending=[]
    check(not pending,'Überschrift ohne Folgeinhalt')
    pages.append({'title':title,'blocks':current})
    return pages,scales

def create(d):
    import lauf

    buf=io.BytesIO()
    c=Canvas(buf,pagesize=A4,invariant=1)
    c.setAuthor('AlpenBuddy')
    c.setTitle('AlpenBuddy | '+d['area'])
    if 'pages' in d:
        pages=d['pages']
        check(pages and any(b.get('url') for p in pages for b in p['blocks']),'Quellenlink fehlt')
        scales=chart_scales(b for p in pages for b in p['blocks'])
    else:
        pages,scales=layout(d)
    for n,page in enumerate(pages,1):
        try:
            label(c,L,H-35,'ALPENBUDDY   /   VERHÄLTNISSE',11,teal,True)
            label(c,R,H-35,'%02d   /   %02d'%(n,len(pages)),10,muted,True,True)
            c.setFillColor(HexColor(light))
            c.rect(L,H-49,R-L,3,stroke=0,fill=1)
            y=header(c,d,page['title'],n==1)
            for b in page['blocks']:
                y=block(c,y,b,scales)
            foot='Recherchestand   '+d['as_of']
            foot.encode('cp1252')
            check(c.stringWidth(foot,'Helvetica',10)<R-L,'Zeitangabe kürzen')
            label(c,L,30,foot)
            if n==len(pages):
                version='AlpenBuddy '+(d.get('alpenbuddy_version') or lauf.analysis_version())
                same_line=c.stringWidth(foot,'Helvetica',10)+c.stringWidth(version,'Helvetica',9)+12<=R-L
                label(c,R,30 if same_line else 15,version,9,right=True)
            c.showPage()
        except (ValueError,KeyError) as e:
            raise ValueError('Seite %d: %s'%(n,e)) from e
    c.save()
    return buf.getvalue()

def validate_block(b):
    # Dieselbe Prüfung wie beim späteren Export, ohne PDF oder Netzabruf.
    block(Canvas(io.BytesIO(), pagesize=A4), H-110, b, chart_scales([b]))


def main():
    import argparse
    import lauf

    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--wetter", type=Path, help="Wetterbefund und Reihen vor Fachurteil prüfen")
    mode.add_argument("--freeze", type=Path, help="Fachübergabe vor Chatabschluss prüfen")
    parser.add_argument("source", nargs="?", type=Path)
    parser.add_argument("dest", nargs="?", type=Path)
    args = parser.parse_args()
    if args.wetter:
        if args.source or args.dest:
            parser.error("--wetter erwartet nur den Laufordner")
        lauf.collect(args.wetter, validate_block, weather_only=True)
        return
    if args.freeze:
        if args.source or args.dest:
            parser.error("--freeze erwartet nur den Laufordner")
        lauf.freeze(args.freeze, validate_block)
        return
    if not args.source or not args.dest:
        parser.error("Eingabe und PDF-Ziel angeben")
    folder, dest = args.source.parent, args.dest
    check(dest.suffix.lower()=='.pdf','PDF-Ziel angeben')
    data = lauf.read(args.source)
    managed = (data.pop("laufpflicht", False) or (folder / "lauf.json").exists()
               or (folder / "stand.json").exists() or any(folder.glob("*.beleg.json"))
               or folder.resolve().parent.name == "laeufe")
    if managed:
        data = lauf.assemble(folder, data, validate_block)
    elif "pages" not in data:
        print("Alt-/Einzeleingabe ohne geprüfte Fachübergabe.", file=sys.stderr)
    pdf = create(data)
    dest.parent.mkdir(parents=True,exist_ok=True)
    with dest.open('xb') as f:
        f.write(pdf)
    print(dest.resolve())


if __name__ == "__main__":
    try:
        main()
    except (ValueError, KeyError, TypeError, OSError, AttributeError) as exc:
        sys.exit(f"Exportprüfung fehlgeschlagen: {exc}")
