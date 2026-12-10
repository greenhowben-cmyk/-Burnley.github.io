"""Refresh latest Burnley home win from football-data.org (all available competitions)."""
import json, os, urllib.request, datetime, pathlib
ROOT=pathlib.Path(__file__).resolve().parent
TOKEN=os.environ['FOOTBALL_DATA_TOKEN']
# Burnley FC team ID on football-data.org is 328.
url='https://api.football-data.org/v4/teams/328/matches?status=FINISHED&limit=500'
req=urllib.request.Request(url,headers={'X-Auth-Token':TOKEN})
with urllib.request.urlopen(req,timeout=30) as response:
    matches=json.load(response)['matches']
wins=[]
for m in matches:
    if m.get('homeTeam',{}).get('id')!=328 or m.get('status')!='FINISHED':continue
    score=m.get('score',{}).get('fullTime',{})
    h,a=score.get('home'),score.get('away')
    if isinstance(h,int) and isinstance(a,int) and h>a:
        wins.append({'date':m['utcDate'][:10], 'opponent':m['awayTeam']['name'], 'score':f'{h}-{a}'})
if not wins:
    raise RuntimeError('No home wins found in API history; preserving existing data rather than guessing.')
latest=max(wins,key=lambda m:m['date'])
old=ROOT/'last-win.json'
if old.exists():
    previous=json.loads(old.read_text())
    if previous.get('date','')>latest['date']:
        latest={k:previous[k] for k in ('date','opponent','score')}
latest['checkedAt']=datetime.datetime.now(datetime.timezone.utc).isoformat()
old.write_text(json.dumps(latest,indent=2)+'\n')
print(latest)
