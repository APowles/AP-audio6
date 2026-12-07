"""Transcribe the French speech of two trailers (timed segments) into trsubs/<name>.json."""
import json, os, sys
from faster_whisper import WhisperModel
root=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
out=os.path.join(root,'trsubs'); os.makedirs(out,exist_ok=True)
m=WhisperModel('medium',device='cpu',compute_type='int8')
for n in ['billes','etranger','haine']:
    p=os.path.join(root,'src',n+'.mp4')
    segs,info=m.transcribe(p,language='fr',vad_filter=False,word_timestamps=False,beam_size=5)
    data=[{'start':round(s.start,2),'end':round(s.end,2),'text':s.text.strip(),'no_speech':round(s.no_speech_prob,2),'avg_logprob':round(s.avg_logprob,2)} for s in segs]
    json.dump({'duration':info.duration,'segments':data},open(os.path.join(out,n+'.json'),'w',encoding='utf-8'),ensure_ascii=False,indent=1)
    print(n,len(data))
