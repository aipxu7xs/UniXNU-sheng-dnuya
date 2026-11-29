import pathlib,hashlib,json,sys
EXPECTED={'drivers/AdrenoMetal/NativeBridgeMetalFrontend.mm': '95655462d2eae7cb1edbee9f6093c181df8553d9e751d40fddac55f61e58f844'}
root=pathlib.Path(sys.argv[1] if len(sys.argv)>1 else 'UniXNU')
for rel,digest in EXPECTED.items():
 assert hashlib.sha256((root/rel).read_bytes()).hexdigest()==digest,rel+' Probe13Origin installed source drift'
src=(root/'drivers/AdrenoMetal/NativeBridgeMetalFrontend.mm').read_text()
assert 'origin13' in src and 'orec.type=33' in src and 'tu_darwin_last_program' in src,'Probe13Origin probe hunk missing from installed source'
assert 'erec.type=20' in src and 'mrec.type=21' in src,'Probe13Origin stacks on CommandErrorTrace: type=20/21 writers missing'
print('PROBE_13_ORIGIN_PREBUILD_SOURCE',json.dumps(EXPECTED,sort_keys=True))
