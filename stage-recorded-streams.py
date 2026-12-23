#!/usr/bin/env python3
"""Stage immutable, verified DirectBible recorded files for Pages, never voice models."""
import argparse, hashlib, json, os, re, shutil, tempfile, urllib.request, zipfile
from pathlib import Path
PIN='c825f07ab91f40ca72caff82428db9490ed939fc9bafa6d67d4b6441a9ba9594'
TAG='recorded-english-v1'
URL_PREFIX='https://github.com/darethehair/DirectBible-Audio/releases/download/'+TAG+'/'
CAP=950_000_000
SHA=re.compile(r'[a-f0-9]{64}')
def sha(b): return hashlib.sha256(b).hexdigest()
def opus_valid(data):
    at=0; flags=0
    while at<len(data):
        if at+27>len(data) or data[at:at+4]!=b'OggS' or data[at+4]!=0: return False
        flags=data[at+5]; n=data[at+26]; start=at+27+n
        if start>len(data): return False
        payload=sum(data[at+27:start])
        if at==0 and (not flags&2 or payload<19 or data[start:start+8]!=b'OpusHead' or not data[start+9]): return False
        at=start+payload
        if at>len(data): return False
    return at==len(data) and bool(flags&4)
def main():
    ap=argparse.ArgumentParser();ap.add_argument('--catalog',type=Path,required=True);ap.add_argument('--archives',type=Path,required=True);ap.add_argument('--output',type=Path,required=True);ap.add_argument('--sample',nargs='*',default=None);ap.add_argument('--download',action='store_true');a=ap.parse_args()
    raw=a.catalog.read_bytes();assert sha(raw)==PIN,'Catalog pin changed'
    catalog=json.loads(raw);assert catalog['schema']==1 and len(catalog['packs'])==66
    rows=catalog['packs'];assert len({(r['witness'],r['book']) for r in rows})==66 and sum(r['recorded'] for r in rows)==31152 and all(r['recorded']==r['expected'] for r in rows)
    selected=[r for r in rows if a.sample is None or r['witness']+'/'+r['book'] in a.sample];assert selected and (a.sample is None or len(selected)==len(a.sample))
    assert not a.output.exists(),'Output must be a new disposable directory'
    a.output.mkdir(parents=True);total=0;tar_estimate=0;count=0
    try:
        for r in selected:
            w,b=r['witness'],r['book'];assert w in ('mt','nt') and re.fullmatch('[A-Za-z0-9]+',b)
            assert r['url'].startswith(URL_PREFIX);name=r['url'][len(URL_PREFIX):]
            assert re.fullmatch('[A-Za-z0-9._-]+\\.zip',name)
            f=a.archives/name
            if not f.exists():
                assert a.download,'Missing archive '+name
                a.archives.mkdir(parents=True,exist_ok=True)
                with urllib.request.urlopen(r['url'],timeout=90) as response, f.open('xb') as sink:
                    left=r['bytes']
                    while chunk:=response.read(256*1024):
                        left-=len(chunk);assert left>=0,'Archive too large';sink.write(chunk)
                    assert left==0,'Archive truncated'
            assert f.stat().st_size==r['bytes'] and hashlib.file_digest(f.open('rb'),'sha256').hexdigest()==r['sha256'],'Archive mismatch '+name
            root=a.output/TAG/w/b;root.mkdir(parents=True)
            with zipfile.ZipFile(f) as z:
                names=[i.filename for i in z.infolist()];assert len(names)==len(set(names))
                meta=z.read('manifest.json');assert sha(meta)==r['manifestSha256']
                m=json.loads(meta);n=m['narrator'];assert m['book']==b and len(m['recordings'])==r['recorded'] and n['format']=='opus'
                if w=='mt': assert (m['type'],m['version'],n['id'],n['layer'],n['witness'])==('directbible-narrator',2,'personal-db-darethehair-mt','direct','mt')
                else: assert (m['type'],m['version'],n['id'],n['layer'],n['corpus'],n['corpusVersion'])==('dgtbible-narrator',1,'personal-dgt-darren','dgt','DGT-NT','v0.93-reviewed-nt')
                assert set(names)=={'manifest.json'}|{v['path'] for v in m['recordings']} and len(names)==r['recorded']+1
                def write(rel,data):
                    nonlocal total,tar_estimate
                    total+=len(data);tar_estimate+=1024+((len(data)+511)//512)*512;assert tar_estimate<CAP,'Pages safety cap exceeded'
                    out=root/rel;out.parent.mkdir(parents=True,exist_ok=True);out.write_bytes(data)
                write('manifest.json',meta)
                ids=set()
                for v in m['recordings']:
                    id=v['nativeId'];assert id not in ids;ids.add(id)
                    mm=re.fullmatch(r'(mt/wlc|nt/dgt)/([A-Za-z0-9]+)/([1-9][0-9]*)/([1-9][0-9]*)([A-Za-z]?)(?:/(p[1-9][0-9]*))?',id)
                    assert mm and mm[1]==('mt/wlc' if w=='mt' else 'nt/dgt') and mm[2]==b
                    path=f'{b}/{int(mm[3]):03}/{int(mm[4]):03}{mm[5]}'+('-'+mm[6] if mm[6] else '')+'.opus';assert v['path']==path
                    assert 0<v['bytes']<=32*1024*1024 and SHA.fullmatch(v['textSha256']) and SHA.fullmatch(v['audioSha256'])
                    assert z.getinfo(path).file_size==v['bytes']
                    data=z.read(path);assert sha(data)==v['audioSha256'] and opus_valid(data),'Recording integrity mismatch: '+id
                    write(path,data);count+=1
            print(f'Verified {w}/{b}: {r["recorded"]} clips; cumulative {count}, {total:,} bytes',flush=True)
        (a.output/'catalog.json').write_bytes(raw)
        (a.output/'index.html').write_text('<!doctype html><meta charset="utf-8"><title>DirectBible recorded audio</title><h1>DirectBible recorded audio</h1><p>Verified Darethehair-generated Scripture verse audio for noncommercial listening. No voice profile or source sample is included. See <a href="https://github.com/darethehair/DirectBible-Audio">source, permission and archive catalog</a>.</p>')
        if a.sample is None: assert count==31152
        print(f'Complete: {count} verified clips, {total:,} bytes, conservative tar estimate {tar_estimate:,}, cap {CAP:,}.')
    except BaseException:
        shutil.rmtree(a.output)
        raise
if __name__=='__main__':main()
