import json,subprocess,re,difflib,os
L=json.load(open('lines.json'));os.makedirs('t',exist_ok=True);res=[]
def norm(s): return re.sub(r'[^a-z0-9 ]','',re.sub(r'\[.*?\]','',s.lower()).replace('-',' ')).split()
for x in L:
    f=f"raw/{x['id']}.mp3"; out=f"t/{x['id']}.wav"
    # trim leading/trailing silence, atempo 1.1
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',f,'-af','silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse,atempo=1.1','-ar','44100',out])
    r=subprocess.run(['curl','-s','https://api.elevenlabs.io/v1/speech-to-text','-H','xi-api-key: dummy','-F','model_id=scribe_v1','-F',f'file=@{f}'],capture_output=True,text=True)
    try: txt=json.loads(r.stdout).get('text','')
    except: txt='ERR'
    a,b=norm(x['text']),norm(txt); sc=difflib.SequenceMatcher(None,a,b).ratio()
    d=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',out],capture_output=True,text=True).stdout or 0)
    res.append({'id':x['id'],'score':round(sc,3),'dur':round(d,2),'stt':txt})
json.dump(res,open('check.json','w'),indent=1)
bad=[r for r in res if r['score']<0.9]
print('total s',round(sum(r['dur'] for r in res),1),'bad',len(bad))
for r in bad: print(r)
