import pandas as pd, numpy as np
df=pd.read_csv('/home/user/tool-results/tt/thetable_master_128_v6_geo.csv',dtype=str).fillna('-')
n=len(df); T=24
def num(s):
    try: return float(str(s).replace(',','').strip())
    except: return np.nan
body=np.array([num(x) for x in df['몸_pct']]); crust=np.array([num(x) for x in df['지각_pct']])
if np.isnan(body).all(): body=np.linspace(0.1,1.0,n)
b=np.nan_to_num(body,nan=np.nanmedian(body)); c=np.nan_to_num(crust,nan=np.nanmedian(crust))
# per-slot loop parameters from its own measured columns
tau = 1.0 + 8.0*(b-b.min())/(np.ptp(b) if np.ptp(b)>0 else 1)     # 1..9 steps
gain= 0.5 + 1.2*(c-c.min())/(np.ptp(c) if np.ptp(c)>0 else 1)     # 0.5..1.7
x=np.zeros(n); store=np.zeros((n,T))
for t in range(T):
    x = x - x/tau + gain*np.sin(2*np.pi*t/T)   # 지연 되먹임 + 24스텝 구동
    store[:,t]=x
# 4-level quantization per step (global thresholds)
qs=np.quantile(store,[0.25,0.5,0.75],axis=None)
sym=np.digitize(store,qs)
def H(z):
    _,cnt=np.unique(z,return_counts=True); p=cnt/cnt.sum(); return float(-(p*np.log2(p)).sum())
def Hcond(a,bb):
    keys=a.astype(str)+'|'+bb.astype(str); _,cnt=np.unique(keys,return_counts=True); p=cnt/cnt.sum()
    hjoint=float(-(p*np.log2(p)).sum())
    _,c2=np.unique(bb,return_counts=True); p2=c2/c2.sum(); hb=float(-(p2*np.log2(p2)).sum())
    return hjoint-hb
slot_idx=np.repeat(np.arange(n),T); step_idx=np.tile(np.arange(T),n); s_flat=sym.reshape(-1)
print('rows',len(s_flat))
print('H(sym)      = %.6f'%H(s_flat))
print('H(sym|slot) = %.6f'%Hcond(s_flat,slot_idx))
print('H(sym|step) = %.6f'%Hcond(s_flat,step_idx))
print('H(slot)     = %.6f'%H(slot_idx))
print('H(step)     = %.6f'%H(step_idx))
print('H(slot,step)= %.6f'%H(slot_idx*100+step_idx))
print('H(slot,step,sym) = %.6f'%H((slot_idx*100+step_idx)*10+s_flat))
print('rank of 128x24 symbol matrix =', np.linalg.matrix_rank(sym.astype(float)))
rows=[tuple(sym[i]) for i in range(n)]
print('distinct slot trajectories =', len(set(rows)), 'of', n)
print('first 3 slots:', sym[:3].tolist())
