"""Vinz spelling test: candidate respellings said by Remy in two real La Haine sentences. Output vinztest/<spelling>__<n>.mp3 (not part of the site)."""
import asyncio, os, edge_tts
OUT=os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))),'vinztest')
os.makedirs(OUT,exist_ok=True)
CANDS=['Vinz','Vince','Veens','Vinze','Veinze','Vainze','Vins','Vinse']
S=["Où {} attend-il ?","{} remet le revolver à Hubert."]
async def one(c,i,s):
    for attempt in range(4):
        try:
            await edge_tts.Communicate(s.format(c),'fr-FR-RemyMultilingualNeural').save(os.path.join(OUT,f'{c}__{i+1}.mp3')); return
        except Exception as e:
            await asyncio.sleep(3)
    print('failed',c,i)
async def main():
    for c in CANDS:
        for i,s in enumerate(S): await one(c,i,s)
asyncio.run(main())
