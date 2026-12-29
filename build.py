"""Build the interactive and publication graphics. render.cjs writes the PNG files."""
import base64
import calendar
import json
from decimal import Decimal
from html import escape

from analysis import ROOT, OUT, SRC, KEYS, STATIONS, read, run
import figure


def compact(data):
    return json.dumps(data,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')


def panel(i):
    name=['Sau','Susqueda'][i]
    labels=[('water','Water pixels'),('observed','Coverage'),('missing','Unobserved'),('mean','Mean storage')]
    values=''.join(f'<div><dt>{label}</dt><dd id="{key}{i}"></dd></div>' for key,label in labels)
    return f"""<section><h3>{name}</h3>
<div class="map"><canvas role="img" id="canvas{i}" aria-label="{name}" width="480" height="320"></canvas>
<span id="none{i}" hidden>No coverage</span></div><dl>{values}</dl></section>"""


def calendar_rows(months):
    rows=[]
    for m in range(12):
        items=[f'<th scope="row">{calendar.month_abbr[m+1]}</th>']
        for y in range(3):
            i=12*y+m
            row=months[i]
            ahead=row['monthly_map_leader']
            text=ahead.capitalize() if ahead!='unknown' else 'Unclear'
            css=ahead+(' full' if row['coverage']=='complete' else '')
            state={'complete':'full coverage','bounded':'partial coverage with clear result','uncertain':'insufficient coverage'}[row['coverage']]
            name=f'{calendar.month_name[m+1]} {2022+y}, {text}, {state}'
            items.append(f'<td><button type="button" data-month="{i}" class="{css}" aria-label="{name}">{text}</button></td>')
        rows.append('<tr>'+''.join(items)+'</tr>')
    return ''.join(rows)


def payload(months,records):
    p={}
    for r in read(SRC/'aca.csv'):
        key=KEYS[STATIONS.index(r['estaci'])]
        p.setdefault(r['dia'][:10],{})[key]=int(Decimal(r['percentatge_volum_embassat'])*10)
    series=[]
    for m in months:
        series.append([[records[d][key] for key in KEYS]+[p[d][key] for key in KEYS]
                       for d in sorted(records) if d.startswith(m['month'])])
    return {'months':months,'records':series,
            'sites':[base64.b64encode((SRC/(k+'.rle')).read_bytes()).decode('ascii') for k in KEYS]}


def build():
    maps,records,months,_,_=run()
    story=json.loads((ROOT/'story.json').read_text())
    url='https://taza.ae/research/satellite/'+story['id']+'/'
    figure.make(maps,months)
    schema={'@context':'https://schema.org','@type':'Dataset','name':story['title'],
            'description':story['dek'],'url':url,'image':[url+'main.png',url+'calendar.png'],
            'creator':{'@type':'Organization','name':'Taza Research','url':'https://taza.ae/research/'},
            'license':'https://creativecommons.org/licenses/by/4.0/',
            'usageInfo':url+'#reuse',
            'conditionsOfAccess':'Source records remain under their own terms. See '+story['sources'][-1]['url'],
            'creditText':story['credit']+' CC BY 4.0 covers the Taza analysis and design only.',
            'isBasedOn':[s['url'] for s in story['sources'][:2]],
            'temporalCoverage':'2022-01-01/2024-12-31',
            'spatialCoverage':{'@type':'Place','name':'Sau and Susqueda, Catalonia, Spain'},
            'distribution':[{'@type':'DataDownload','name':title,'contentUrl':url+file,'encodingFormat':'text/csv'}
                           for file,title in [('months.csv','Monthly map comparisons'),('daily.csv','Daily volume differences')]]}
    script=(ROOT/'map.js').read_text().replace('@@payload@@',compact(payload(months,records)))
    julys='<div class="july"><table><caption>Water pixels and mean storage</caption><thead><tr><th scope="col">July</th><th scope="col">Sau</th><th scope="col">Susqueda</th></tr></thead><tbody>'
    for r in months:
        if r['month'].endswith('-07'):
            julys+='<tr><th scope="row">'+r['month'][:4]+'</th>'
            for k in KEYS:
                julys+=f'<td>{r[k+"_water"]:,}<small>{r[k+"_mean_hm3"]:.1f} hm³</small></td>'
            julys+='</tr>'
    julys+='</tbody></table><p class="note">The first number counts water cells in the window. Below it is the reservoir’s mean storage in millions of cubic metres.</p></div>'
    sections=''
    for i,s in enumerate(story['sections']):
        sections+='<h2>'+escape(s['title'])+'</h2>'+''.join('<p>'+escape(p)+'</p>' for p in s['paragraphs'])
        if i==1:
            sections+=julys
    options=''.join(f'<option value="{i}">{calendar.month_name[i%12+1]} {2022+i//12}</option>' for i in range(36))
    fields=dict(url=url,mast=(ROOT/'art/mast.svg').read_text(),script=script,schema=compact(schema),
                panels=panel(0)+panel(1),options=options,calendar=calendar_rows(months),sections=sections,
                sources=''.join('<li><a href="'+escape(s['url'])+'">'+escape(s['name'])+'</a></li>' for s in story['sources']))
    fields.update({k:escape(v) for k,v in story.items() if isinstance(v,str)})
    page=(ROOT/'page.html').read_text()
    for k,v in fields.items():
        page=page.replace('@@'+k+'@@',v)
    assert '@@' not in page
    (OUT/'index.html').write_text(page)
    (OUT/'story.json').write_bytes((ROOT/'story.json').read_bytes())


if __name__=='__main__':
    build()
