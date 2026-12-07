"""Second listen to the Un sac de billes trailer: large-v3, several settings, problem windows slowed/boosted."""
import json, os, subprocess
import numpy as np
from faster_whisper import WhisperModel
root=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
out=os.path.join(root,'trsubs'); os.makedirs(out,exist_ok=True)
p=os.path.join(root,'src','billes.mp3')
PROMPT="Un sac de billes, film sur deux frères juifs, Joseph et Maurice Joffo, dans la France occupée en 1942. Dialogue en français, enfants, police, fuite, étoile jaune."
WIN=[(0,13),(22,27),(36,47),(72,81),(88,97),(97,109)]
res={}
for mname in ['large-v3','medium']:
    m=WhisperModel(mname,device='cpu',compute_type='int8')
    for (a,b) in WIN:
        for tempo in ['1.0','0.8']:
            for filt in ['plain','boost']:
                af=[]
                if tempo!='1.0': af.append('atempo='+tempo)
                if filt=='boost': af.append('highpass=f=120,lowpass=f=7000,dynaudnorm=f=150:g=15')
                cmd=['ffmpeg','-v','error','-ss',str(a),'-t',str(b-a),'-i',p]+(['-af',','.join(af)] if af else [])+['-f','f32le','-ac','1','-ar','16000','-']
                raw=subprocess.run(cmd,capture_output=True,check=True).stdout
                aud=np.frombuffer(raw,dtype=np.float32)
                for usep in [False,True]:
                    segs,_=m.transcribe(aud,language='fr',vad_filter=False,condition_on_previous_text=False,beam_size=5,temperature=[0,0.2],initial_prompt=PROMPT if usep else None)
                    t=[(round(s.start*float(tempo)+a,1),s.text.strip()) for s in segs]
                    res[f'{mname}|{a}-{b}|tempo{tempo}|{filt}|prompt{int(usep)}']=t
json.dump(res,open(os.path.join(out,'billes_relisten.json'),'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print(len(res))
