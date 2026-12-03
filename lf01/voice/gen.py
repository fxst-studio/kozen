import json,os,subprocess,sys,time
L=json.load(open('lines.json'))
V={'will':'bIHbv24MWmeRgasZH58o','bill':'pqHfZKP75CvOlQylNhV4'}
os.makedirs('raw',exist_ok=True)
for x in L:
    out=f"raw/{x['id']}.mp3"
    if os.path.exists(out) and os.path.getsize(out)>2000: continue
    body=json.dumps({'text':x['text'],'model_id':'eleven_v3','voice_settings':{'stability':0.35 if x['voice']=='will' else 0.5,'similarity_boost':0.7,'style':0.45}})
    for attempt in range(3):
        r=subprocess.run(['curl','-s','-o',out,'-w','%{http_code}','-X','POST',f"https://api.elevenlabs.io/v1/text-to-speech/{V[x['voice']]}?output_format=mp3_44100_128",'-H','xi-api-key: dummy','-H','Content-Type: application/json','-d',body],capture_output=True,text=True)
        if r.stdout=='200': break
        print(x['id'],r.stdout,open(out).read()[:200] if os.path.exists(out) else '',flush=True); time.sleep(3)
    print(x['id'],r.stdout,flush=True)
