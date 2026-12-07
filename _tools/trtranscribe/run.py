"""Transcribe the French speech of two trailers (timed segments) into trsubs/<name>.json."""
import json, os, sys, subprocess
import numpy as np
from faster_whisper import WhisperModel
root=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
out=os.path.join(root,'trsubs'); os.makedirs(out,exist_ok=True)
m=WhisperModel('medium',device='cpu',compute_type='int8')
for n in ['billes','etranger']:
    p=os.path.join(root,'src',n+'.mp3')
    raw=subprocess.run(['ffmpeg','-v','error','-i',p,'-f','f32le','-ac','1','-ar','16000','-'],capture_output=True,check=True).stdout
    aud=np.frombuffer(raw,dtype=np.float32)
    segs,info=m.transcribe(aud,language='fr',vad_filter=True,vad_parameters=dict(min_silence_duration_ms=250),word_timestamps=True,condition_on_previous_text=False,beam_size=5)
    data=[{'start':round(s.start,2),'end':round(s.end,2),'text':s.text.strip(),'no_speech':round(s.no_speech_prob,2),'avg_logprob':round(s.avg_logprob,2),'words':[[round(w.start,2),round(w.end,2),w.word.strip(),round(w.probability,2)] for w in s.words]} for s in segs]
    json.dump({'duration':info.duration,'segments':data},open(os.path.join(out,n+'_w.json'),'w',encoding='utf-8'),ensure_ascii=False,indent=1)
    print(n,len(data))
