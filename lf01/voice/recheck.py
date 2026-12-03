import json,subprocess,re,difflib,time
L={x['id']:x for x in json.load(open('lines.json'))};res=json.load(open('check.json'))
def norm(s): return re.sub(r'[^a-z0-9 ]','',re.sub(r'\[.*?\]','',s.lower()).replace('-',' ')).split()
for r in res:
    if r['stt'] not in ('','ERR'): continue
    for k in range(3):
        o=subprocess.run(['curl','-s','https://api.elevenlabs.io/v1/speech-to-text','-H','xi-api-key: dummy','-F','model_id=scribe_v1','-F',f"file=@raw/{r['id']}.mp3"],capture_output=True,text=True).stdout
        try: t=json.loads(o).get('text','')
        except: t=''
        if t: break
        print(r['id'],o[:150]); time.sleep(5)
    r['stt']=t; r['score']=round(difflib.SequenceMatcher(None,norm(L[r['id']]['text']),norm(t)).ratio(),3)
    time.sleep(1)
json.dump(res,open('check.json','w'),indent=1)
for r in res:
    if r['score']<0.9: print(r)
