#!/usr/bin/env python3
"""Append a tiny exact v2 correction overlay to the unchanged v1 Pages tree.
Private template; bind finalized catalog SHA before release. No uploads.
"""
import argparse, hashlib, json, pathlib, re, subprocess, sys, urllib.request, zipfile, shutil
HERE=pathlib.Path(__file__).resolve().parent
V1='recorded-english-v1';V2='recorded-english-v2'
PIN_OLD='c825f07ab91f40ca72caff82428db9490ed939fc9bafa6d67d4b6441a9ba9594'
PIN_NEW='1c16ffb2091e0730c5df88ff7b8cc60977b12eb859c280e9f78a9494cbb65582'
CAP=950_000_000
EXPECTED_IDS={'mt/wlc/Exod/4/9','nt/dgt/John/5/2','nt/dgt/Rev/18/3','nt/dgt/John/8/6','nt/dgt/Luke/8/43','nt/dgt/John/8/9','nt/dgt/John/8/10','nt/dgt/Rom/14/21'}
SHA=re.compile('[a-f0-9]{64}')
EXPECTED_REPAIRS={'mt/wlc/Exod/4/9': {'audioSha256': '2fd556849a40df819e1ba03129756732d6068a74a017fe307493ab0ba8e0f2b3',
                     'bytes': 48097,
                     'oldAudioSha256': 'fd96c231c0b1b62ae936fb292768652043e425d2b699834d55992e9c57b386f5',
                     'oldTextSha256': '366ab5d1f9e1239e0d574124d9ba5575b0887836f60ef677dd4697014be90756',
                     'textSha256': '21c28bd74740ad1874d94a346e194cb66c925d45734d9a2d4eb131e738a5c6b6'},
 'nt/dgt/John/5/2': {'audioSha256': '0b41121ac23933076f66f785828a29496e064e27992768fe9f427ae4c77a4cf0',
                     'bytes': 24399,
                     'oldAudioSha256': 'ab82b8f0d680136d30932a59f3ccca7c93da7427659e413dc4f8bab26e1d8f34',
                     'oldTextSha256': '7d9ef7d196d42572fc04cb12a8e6f3d97d9641cb902129e7c86abb52bbb57676',
                     'textSha256': 'ec5a82c669c0ec1e06baba4803218e4b4bcee285dd77047a32e790de4678c335'},
 'nt/dgt/John/8/10': {'audioSha256': '677b444ae069ad796de800b60553159a21fcf4a4e628840b50157d4a795b6b7d',
                      'bytes': 29059,
                      'oldAudioSha256': '49ef42d1810c34c0ee5f2e64bb415b3fad4a749b11bbfb502b9109a70e9890f3',
                      'oldTextSha256': '415e106333727f7ffaf0b63b1bb8f7c06347eee5df6f0d407db48419d472cda8',
                      'textSha256': 'b943b60ee9794527b4b605b9f968f5374c123eb77e570dc5650cbb059765848e'},
 'nt/dgt/John/8/6': {'audioSha256': '2e9a0f4193dc62550d323bc7d0a7624ed8e1b44c702b7e259746f93429c8ac2f',
                     'bytes': 34859,
                     'oldAudioSha256': '9f16a9c7d87b6a31c9d3c802c358c44b6896dbda01ec7ac6ded8d40fcc6b4c98',
                     'oldTextSha256': '3d9ae73c9c12d2d06ef90d062f4e78c2a7e8135f86e6105132ca3fa0d78a2594',
                     'textSha256': 'e818b09e88fbb8d6d82f324344e4ad19bae22071e22de003e8c057f0ade5863e'},
 'nt/dgt/John/8/9': {'audioSha256': '4fb516f327cef0d30b72dd9d16052bbf7bbc8d5299abd7b38089ed8b65beee82',
                     'bytes': 40527,
                     'oldAudioSha256': 'aa56404cab6161720020c872891e7b8c02da4a7da330c92f9610c4d9386d3c5e',
                     'oldTextSha256': '4773cf9693215c6239bb72e506b26aa029e150ebd3f5a7482195c1cc2923a710',
                     'textSha256': '752fc655be5df55a81fc62b44012d30dbf12d0d06c45888e9693fc8cd010ac54'},
 'nt/dgt/Luke/8/43': {'audioSha256': 'ac02a222d5052723305630ab8929229c42218086f3d3c2e3d0f3626b44e1bc96',
                      'bytes': 29842,
                      'oldAudioSha256': '76aa484c4c2bb6098b5e2f9c9a365aaa26d05a8125f7e4604b9e884e19701ed1',
                      'oldTextSha256': 'e5e24960508c522889ecff2103bb9812850ff9514cba856db5fc1bdebe8e3b16',
                      'textSha256': 'a6908a025d3883bbe0ea7197cbb4ce02ec548f3b976750c3662fd4d90abfa523'},
 'nt/dgt/Rev/18/3': {'audioSha256': '4a177efee351c0ab66f4421205abd44f370a1e584e605dd9611e97783db8d2fb',
                     'bytes': 45094,
                     'oldAudioSha256': '6dcf29ff8abdfabe2b5f4bca05373e6aab70666de8ecf4f81d0d105875c7f7c7',
                     'oldTextSha256': '7a472238d7bfac98278309e135865ac0036d19969e33fd22a5eaaa44b9cfa13e',
                     'textSha256': 'b012d26e86bd767f2b7be3ff41dbc1363e468466a0e1e02233e95f00d93bf6d3'},
 'nt/dgt/Rom/14/21': {'audioSha256': 'ffb6bb803269671aed48cc4574caf40132b63023e6ce98c9740143b6e18135bd',
                      'bytes': 31767,
                      'oldAudioSha256': '30e5dd9ab620a378b3f6ae5a14cc30a6b6f93bd658959fae76561f162d42943f',
                      'oldTextSha256': '93bc54a96bb2eeb7a992e0aa0600dcc8c922963c9d31f5024268512eb4d22c16',
                      'textSha256': '5fac45eacbc1b6beece2a6ce56f09c3e162b7cddb1b56059b3936a0be23e5665'}}
import importlib.util
legacy=importlib.util.spec_from_file_location('stage_v1',HERE/'stage-recorded-streams.py')
legacy_module=importlib.util.module_from_spec(legacy);legacy.loader.exec_module(legacy_module)
def need(ok,msg):
 if not ok:raise ValueError(msg)
def sha(b):return hashlib.sha256(b).hexdigest()
def filehash(p):
 with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def fetch(row,archives,download):
 prefix=f'https://github.com/darethehair/DirectBible-Audio/releases/download/{V2}/'
 need(row['url'].startswith(prefix),'Unexpected replacement asset URL')
 name=row['url'][len(prefix):];need(re.fullmatch('[A-Za-z0-9._-]+\\.zip',name),'Unsafe archive name')
 path=archives/name
 if not path.exists():
  need(download,'Missing immutable replacement asset '+name)
  archives.mkdir(parents=True,exist_ok=True)
  partial=path.with_suffix('.partial')
  try:
   with urllib.request.urlopen(row['url'],timeout=90) as r,partial.open('xb') as f:
    left=row['bytes']
    while b:=r.read(256*1024):
     left-=len(b);need(left>=0,'Archive too large');f.write(b)
    need(left==0,'Archive incomplete')
   need(filehash(partial)==row['sha256'],'Archive mismatch')
   partial.replace(path)
  finally:partial.unlink(missing_ok=True)
 need(path.stat().st_size==row['bytes'] and filehash(path)==row['sha256'],'Archive hash mismatch')
 return path
def main():
 p=argparse.ArgumentParser(description=__doc__)
 p.add_argument('--catalog',type=pathlib.Path,required=True);p.add_argument('--v2-catalog',type=pathlib.Path,required=True)
 p.add_argument('--archives',type=pathlib.Path,required=True);p.add_argument('--v2-archives',type=pathlib.Path,required=True)
 p.add_argument('--output',type=pathlib.Path,required=True);p.add_argument('--download',action='store_true');p.add_argument('--sample',nargs='*')
 a=p.parse_args()
 oldraw=a.catalog.read_bytes();newraw=a.v2_catalog.read_bytes()
 need(sha(oldraw)==PIN_OLD and sha(newraw)==PIN_NEW,'Catalog pin mismatch')
 old=json.loads(oldraw);new=json.loads(newraw)
 need(old['schema']==new['schema']==1 and len(old['packs'])==len(new['packs'])==66 and not new.get('pendingAudioCorrections'),'Invalid catalog')
 new_keys={};ids=set()
 for r0,r1 in zip(old['packs'],new['packs'],strict=True):
  key=r0['witness']+'/'+r0['book'];need(r1['witness']+'/'+r1['book']==key,'Book order')
  need(r1['recorded']==r0['recorded']==r1['expected']==r0['expected'],'Coverage changed')
  if r0==r1:continue
  need(r1['streamTag']==V2 and set(r1)==set(r0)|{'streamTag','replacementIds'},'Invalid replacement row')
  for k in r0:
   if k not in ('sha256','bytes','manifestSha256','url'):need(r1[k]==r0[k],('changed unapproved field',k))
  replacements=set(r1['replacementIds']);need(len(replacements)==len(r1['replacementIds']) and replacements and not(ids&replacements),'duplicate replacement')
  need(all(r.startswith(('nt/dgt/' if r1['witness']=='nt' else 'mt/wlc/')+r1['book']+'/') for r in replacements),'wrong witness/book')
  ids|=replacements;new_keys[key]=(r0,r1,replacements)
 need(ids==EXPECTED_IDS and len(new_keys)==5 and sum(r['recorded'] for r in new['packs'])==31152,'Replacement inventory mismatch')
 cmd=[sys.executable,str(HERE/'stage-recorded-streams.py'),'--catalog',str(a.catalog),'--archives',str(a.archives),'--output',str(a.output)]
 if a.download:cmd+=['--download']
 if a.sample is not None:cmd+=['--sample',*a.sample]
 subprocess.run(cmd,check=True)
 try:
  count=unchanged=0
  for key,(r0,r1,expected) in new_keys.items():
   if a.sample is not None and key not in a.sample:continue
   w,b=key.split('/');base=a.output/V1/w/b
   oldmeta=(base/'manifest.json').read_bytes();need(sha(oldmeta)==r0['manifestSha256'],'v1 manifest changed');m0=json.loads(oldmeta)
   f=fetch(r1,a.v2_archives,a.download)
   with zipfile.ZipFile(f) as z:
    meta=z.read('manifest.json');need(sha(meta)==r1['manifestSha256'],'v2 manifest mismatch');m1=json.loads(meta)
    need(not m1.get('pendingAudioCorrections'),'Draft manifest forbidden')
    need(set(m1)==set(m0) and all(m0[k]==m1[k] for k in m0 if k not in ('recordings','source')),'Unapproved manifest field')
    src=m1['source'];need(re.fullmatch('[a-f0-9]{40}',src['publicRevision']) and SHA.fullmatch(src['pin']),'Invalid new Scripture source identity')
    rows0=m0['recordings'];rows1=m1['recordings'];need(len(rows0)==len(rows1)==r1['recorded'],'Coverage mismatch')
    names=z.namelist();need(len(names)==len(set(names)) and set(names)=={'manifest.json',*(r['path'] for r in rows1)},'Unexpected ZIP member')
    out=a.output/V2/w/b;out.mkdir(parents=True,exist_ok=True)
    (out/'manifest.json').write_bytes(meta)
    seen=set()
    for a0,a1 in zip(rows0,rows1,strict=True):
     need(a0['path']==a1['path'] and a0['nativeId']==a1['nativeId'],'Changed verse/path identity')
     data=z.read(a1['path']);need(len(data)==a1['bytes'] and sha(data)==a1['audioSha256'] and SHA.fullmatch(a1['textSha256']),'Replacement archive content mismatch')
     ref=a1['nativeId']
     if ref in expected:
      need(a0['audioSha256']!=a1['audioSha256'] and a0['textSha256']!=a1['textSha256'],'Correction did not replace both text and clip')
      need(set(a0)==set(a1) and all(a0[k]==a1[k] for k in a0 if k not in ('bytes','seconds','audioSha256','textSha256')),'Correction metadata mismatch')
      fix=EXPECTED_REPAIRS[ref]
      need(a0['textSha256']==fix['oldTextSha256'] and a0['audioSha256']==fix['oldAudioSha256'] and a1['textSha256']==fix['textSha256'] and a1['audioSha256']==fix['audioSha256'] and a1['bytes']==fix['bytes'],'Exact approved audio/text receipt mismatch')
      need(0<a1['bytes']<=32*1024*1024 and legacy_module.opus_valid(data),'Bad clip size or format')
      p=out/a1['path'];p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(data)
      seen.add(ref);count+=1
     else:
      need(a0==a1 and data==(base/a0['path']).read_bytes(),'Unchanged recording differed');unchanged+=1
    need(seen==expected,'Missing exact replacement')
  (a.output/'catalog-v2.json').write_bytes(newraw)
  need((a.output/'catalog.json').read_bytes()==oldraw,'v1 catalog changed')
  if a.sample is None:need(count==8,'Incorrect total overlay')
  files=[p for p in a.output.rglob('*') if p.is_file()]
  size=sum(p.stat().st_size for p in files);tar_est=sum(1024+(p.stat().st_size+511)//512*512 for p in files)
  need(tar_est<CAP,'Pages safety cap exceeded after overlay')
  print(f'Overlay: {count} replacement clips; {unchanged} unchanged verified clips left at v1; {size:,} bytes total; conservative tar {tar_est:,}, cap {CAP:,}')
 except BaseException:
  shutil.rmtree(a.output);raise
if __name__=='__main__':main()
