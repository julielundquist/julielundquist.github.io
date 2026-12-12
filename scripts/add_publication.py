"""Append a Crossref record after interactive review. Requires PyYAML and internet."""
import sys,json,urllib.request,urllib.parse,pathlib,yaml
p=pathlib.Path(__file__).resolve().parents[1]/'_data/publications.yml'
doi=sys.argv[1].removeprefix('https://doi.org/').strip(); url='https://doi.org/'+doi
rows=yaml.safe_load(p.read_text()) or []
if any(r.get('doi','').lower()==url.lower() for r in rows): sys.exit('DOI already present')
with urllib.request.urlopen('https://api.crossref.org/works/'+urllib.parse.quote(doi,safe=''),timeout=30) as f: m=json.load(f)['message']
authors=', '.join(' '.join(filter(None,[a.get('given'),a.get('family')])) or a.get('name','') for a in m.get('author',[])); year=m['issued']['date-parts'][0][0]; title=m['title'][0]; journal='; '.join(m.get('container-title',[])); typ={'journal-article':'Journal article','proceedings-article':'Conference paper','book-chapter':'Book chapter','posted-content':'Preprint','report':'Technical report'}.get(m.get('type'),'Other'); citation=f'{authors}, {year}: {title}. {journal}, '+', '.join(str(m[k]) for k in ['volume','page','article-number'] if k in m)+'. '+url
r=dict(id='doi-'+doi,title=title,authors=authors,year=year,journal=journal,type=typ,status='Preprint' if typ=='Preprint' else 'Published (Crossref)',doi=url,url=url,citation=citation,members=[],themes=[],campaigns=[])
print(citation); print('Themes: wind-energy, boundary-layer, multiscale-modeling, extreme-weather, urban-coastal, scientific-ai')
for k in ['themes','members','campaigns']: r[k]=[v.strip() for v in input(k+' (comma separated): ').split(',') if v.strip()]
if input('Append record? [y/N] ').lower()=='y':
 rows.append(r);rows.sort(key=lambda x:-(x.get('year') or 0));p.write_text(yaml.safe_dump(rows,allow_unicode=True,sort_keys=False,width=110))
