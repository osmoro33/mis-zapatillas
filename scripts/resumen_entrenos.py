import json,os,sys
acts=json.load(open(sys.argv[1]))
gear={g['id']:g['name'] for g in json.load(open(sys.argv[2]))}
out={}
for a in acts:
    ty=a.get('type') or ''
    g=(a.get('gear') or {}).get('id')
    if 'Run' not in ty or g not in gear: continue
    dist=a.get('distance') or 0
    sp=a.get('average_speed') or 0
    hr=a.get('average_heartrate')
    out.setdefault(gear[g],[]).append({'d':(a.get('start_date_local') or '')[:10],'n':a.get('name') or '','km':round(dist/1000,2),'p':round(1000/sp) if sp>0 else None,'h':round(hr) if hr else None,'i':a.get('id'),'s':a.get('strava_id')})
for v in out.values(): v.sort(key=lambda r:r['d'],reverse=True)
json.dump(out,open(sys.argv[3],'w'),ensure_ascii=False,separators=(',',':'))
print({k:len(v) for k,v in out.items()})
