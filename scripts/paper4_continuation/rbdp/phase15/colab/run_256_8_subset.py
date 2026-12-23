import json,glob,subprocess,sys,os
D='/content/drive/MyDrive/rbdp_phase15'
B='/content/bundle/rbdp'
TH=float(os.environ.get('TH','42'))
pk={}
for f in glob.glob(D+'/colab_scaling*.jsonl'):
    for l in open(f):
        r=json.loads(l); m=r.get('peak_rss_mb')
        if m: pk[(r['id'],r['T'],r['B'])]=m
def est(i):
    a=pk.get((i,128,8)); b=pk.get((i,256,6))
    return max(2.4*a if a else 0, 2.0*b if b else 0)
cand=sorted({k[0] for k in pk}, key=est)
ids=[i for i in cand if 0<est(i)<=TH]
json.dump({'rule':'est GB <= %s'%TH,'ids':ids,'est':{i:round(est(i),1) for i in ids}}, open(D+'/subset_256_8_ids.json','w'))
print('subset',len(ids),'of',len(cand),'est GB',[round(est(i)) for i in ids],flush=True)
OUT=D+'/colab_scaling_256_8_subset.jsonl'
cmd=[sys.executable,'-u',B+'/scripts/paper4_continuation/rbdp/phase15/scaling.py','--cells=256:8:0.1','--workers=1','--hours=23','--out='+OUT,'--ids='+';'.join(ids)]
env=dict(os.environ,PYTHONPATH=B+'/src')
sys.exit(subprocess.run(cmd,cwd=B,env=env).returncode)
