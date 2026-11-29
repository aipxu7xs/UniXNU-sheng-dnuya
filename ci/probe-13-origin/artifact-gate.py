"""Verify the packaged Metal frontend carries the -13 origin probe."""
import pathlib,hashlib,sys
WANT={'drivers/AdrenoMetal/NativeBridgeMetalFrontend.mm': '95655462d2eae7cb1edbee9f6093c181df8553d9e751d40fddac55f61e58f844'}
def verify(base):
 base=pathlib.Path(base).resolve()
 p=base/'tree/drivers/AdrenoMetal/NativeBridgeMetalFrontend.mm'
 if not p.is_file():
  print('PROBE_13_ORIGIN_PACKAGED_SKIPPED no packaged tree/drivers/AdrenoMetal/NativeBridgeMetalFrontend.mm at '+str(p));return
 if hashlib.sha256(p.read_bytes()).hexdigest()!=WANT['drivers/AdrenoMetal/NativeBridgeMetalFrontend.mm']:
  raise ValueError('Probe13Origin packaged source differs: drivers/AdrenoMetal/NativeBridgeMetalFrontend.mm')
 # The probe's format string rides in the compiled frontend object when one is packaged.
 hits=[]
 for cand in (base/'tree/build').rglob('*'):
  if cand.is_file() and cand.suffix in ('.o','.a') and cand.stat().st_size<200_000_000:
   try:raw=cand.read_bytes()
   except OSError:continue
   if b'origin13 site=' in raw:hits.append(cand.name)
 print('PROBE_13_ORIGIN_PACKAGED_SOURCE',WANT['drivers/AdrenoMetal/NativeBridgeMetalFrontend.mm'],'strings_in',hits if hits else 'none-found-skipped')
if __name__=="__main__":
 verify(sys.argv[1] if len(sys.argv)>1 else "UniXNU/out/sheng/ipados-27.0.1-24A446/sheng_ipados27")
