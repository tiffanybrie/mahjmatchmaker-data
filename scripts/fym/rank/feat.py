import json,re,numpy as np
from skimage.color import rgb2lab,deltaE_ciede2000
D=json.load(open('/tmp/fymbk/D.json')); O=D['order']; M=D['mats']; S=D['sets']
C=json.load(open('/tmp/fymrepo/config/fym-colour-oct25.json')); TC=json.load(open('/tmp/fymbk/tilecol.json'))
lab=lambda hs: rgb2lab(np.array([[[int(h[k:k+2],16)/255 for k in(1,3,5)] for h in hs]]))[0]
def sw(m): return (C['mats'].get(m) or {}).get('sw') or M[m].get('ms') or []
K=[m for m in O if not M[m].get('hid') and len(sw(m))>=1]; KI={m:i for i,m in enumerate(K)}
ML=[lab([a for a,_ in sw(m)]) for m in K]; MW=[np.array([w for _,w in sw(m)],float) for m in K]; MW=[w/w.sum() for w in MW]
ALL=np.concatenate(ML); seg=np.cumsum([0]+[len(x) for x in ML]); AW=np.concatenate(MW)
sumr=lambda v: np.add.reduceat(v,seg[:-1],axis=-1)
minr=lambda v: np.minimum.reduceat(v,seg[:-1],axis=-1); maxr=lambda v: np.maximum.reduceat(v,seg[:-1],axis=-1)
Ach=np.hypot(ALL[:,1],ALL[:,2])
m_viv=sumr(AW*(Ach>=38)); m_neu=sumr(AW*(Ach<9)); m_L=sumr(AW*ALL[:,0]); m_ch=sumr(AW*Ach); m_dark=sumr(AW*(ALL[:,0]<35)); m_warm=sumr(AW*ALL[:,2]); m_red=sumr(AW*ALL[:,1])
hol=np.array([bool(M[m].get('hol')) for m in K],float)
kd=lambda d,s: np.exp(-(d/s)**2)
def feats(s):
    t=TC[s['slug']]; b=t['back'] or (t['faces'][0][0] if t['faces'] else '#999999'); f=t['faces'] or [[b,1.]]
    c=C['sets'].get(s['slug'],{}); 
    lb=lab([b]); lf=lab([x for x,_ in f]); wf=np.array([w for _,w in f]); wf=wf/wf.sum()
    db=deltaE_ciede2000(np.repeat(lb,len(ALL),0),ALL)
    df=np.stack([deltaE_ciede2000(np.repeat(l[None],len(ALL),0),ALL) for l in lf])
    far=deltaE_ciede2000(lf,np.repeat(lb,len(lf),0)); acc=np.where((far>14)&(np.hypot(lf[:,1],lf[:,2])>10))[0]
    F=[minr(db),sumr(AW*kd(db,10)),sumr(AW*kd(db,20)),sumr(AW*db)]
    mf=minr(df); F+=[(mf*wf[:,None]).sum(0),mf.max(0)]
    dall=np.minimum(df.min(0),db); F+=[sumr(AW*dall),sumr(AW*kd(dall,10)),sumr(AW*kd(dall,18))]
    if len(acc):
        ka=np.stack([np.minimum(1,sumr(AW*kd(df[a],13))/.1) for a in acc]); F+=[ka.mean(0),ka.max(0),minr(df[acc].min(0))]
    else: F+=[np.zeros(len(K)),np.zeros(len(K)),np.full(len(K),20.)]
    bc=np.hypot(lb[0,1],lb[0,2]); fch=np.hypot(lf[:,1],lf[:,2]); tv=.5*(bc>=38)+.5*(wf*(fch>=38)).sum(); tm=.5*bc+.5*(wf*fch).sum(); tL=.5*lb[0,0]+.5*(wf*lf[:,0]).sum()
    tw=.5*lb[0,2]+.5*(wf*lf[:,2]).sum(); tr=.5*lb[0,1]+.5*(wf*lf[:,1]).sum()
    F+=[np.abs(m_viv-tv),m_viv-tv,np.abs(m_ch-tm),m_ch-tm,np.abs(m_L-tL),m_L-tL,np.abs(m_warm-tw),np.abs(m_red-tr)]
    # hue agreement with the back
    if bc>8:
        dh=np.abs(np.arctan2(ALL[:,2],ALL[:,1])-np.arctan2(lb[0,2],lb[0,1])); dh=np.minimum(dh,2*np.pi-dh); F+=[sumr(AW*((dh<.45)&(Ach>9)))]
    else: F+=[m_neu]
    F+=[m_neu,m_dark,m_L,m_ch,np.full(len(K),bc),np.full(len(K),lb[0,0])]
    X=np.stack(F,1)
    same=np.array([M[m].get('bn')==s['maker'] for m in K],float); X=np.column_stack([X,hol,same])
    return X
