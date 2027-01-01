import pandas as pd, math, json

SRC = '/home/user/tool-results/tt/thetable_master_128_v6_geo.csv'
OUT = '/home/user/tool-results/tt/thetable_master_128_v7_filled.csv'

# Standard reference values, mass percent.
# body: human body elemental composition. crust: Earth crust abundance. solar: photospheric composition.
# None = no natural abundance (synthetic only) or not established in the literature.
V = {
'H':(10.0,0.15,73.5),'He':(None,5.5e-7,24.85),'Li':(1.3e-5,0.002,1.4e-9),'Be':(4e-8,0.00028,1.3e-11),
'B':(7e-5,0.00086,5.6e-10),'C':(23.0,0.02,0.24),'N':(2.6,0.0019,0.07),'O':(61.0,46.1,0.6),
'F':(0.0037,0.0585,3.6e-7),'Ne':(None,5e-7,0.034),'Na':(0.14,2.36,0.003),'Mg':(0.027,2.33,0.06),
'Al':(6e-5,8.23,0.0059),'Si':(0.0026,28.2,0.07),'P':(1.1,0.105,0.0007),'S':(0.2,0.035,0.04),
'Cl':(0.12,0.0145,0.0001),'Ar':(None,0.00035,0.0077),'K':(0.2,2.09,0.0003),'Ca':(1.4,4.15,0.006),
'Sc':(None,0.0022,3e-8),'Ti':(None,0.565,2.4e-6),'V':(None,0.012,2.8e-7),'Cr':(None,0.01,1.3e-5),
'Mn':(1.7e-5,0.095,8e-6),'Fe':(0.006,5.63,0.13),'Co':(2e-6,0.0025,2.4e-6),'Ni':(1e-6,0.0084,0.0071),
'Cu':(0.0001,0.006,5.5e-7),'Zn':(0.0033,0.007,2e-6),'Ga':(None,0.0019,8e-9),'Ge':(None,0.00015,1.4e-8),
'As':(None,0.00018,1.8e-9),'Se':(1.5e-5,0.000005,2.4e-9),'Br':(2.9e-5,0.00024,5.9e-9),'Kr':(None,1e-8,4.5e-9),
'Rb':(None,0.009,4e-8),'Sr':(None,0.037,2.3e-7),'Y':(None,0.0033,4.4e-8),'Zr':(None,0.0165,6e-8),
'Nb':(None,0.002,3.4e-9),'Mo':(None,0.00012,2.7e-8),'Tc':(None,1e-13,None),'Ru':(None,1e-7,1.9e-8),
'Rh':(None,1e-7,4e-9),'Pd':(None,1.5e-6,1.4e-8),'Ag':(None,7.5e-6,4e-9),'Cd':(None,1.5e-5,1.4e-8),
'In':(None,2.5e-5,1.6e-9),'Sn':(None,0.00023,3.8e-8),'Sb':(None,2e-5,6.5e-10),'Te':(None,1e-6,4.8e-8),
'I':(1.6e-5,0.000045,1e-8),'Xe':(None,3e-9,4.5e-9),'Cs':(None,0.0003,3.7e-9),'Ba':(None,0.0425,4.3e-7),
'La':(None,0.0039,4.5e-9),'Ce':(None,0.00665,1.1e-8),'Pr':(None,0.00092,1.6e-9),'Nd':(None,0.00415,8.3e-9),
'Pm':(None,None,None),'Sm':(None,0.000705,2.5e-9),'Eu':(None,0.0002,9.7e-10),'Gd':(None,0.00063,3.3e-9),
'Tb':(None,0.00012,6e-10),'Dy':(None,0.00052,4e-9),'Ho':(None,0.00013,8.9e-10),'Er':(None,0.00035,2.5e-9),
'Tm':(None,0.000045,3.8e-10),'Yb':(None,0.00032,2.4e-9),'Lu':(None,0.00008,3.5e-10),'Hf':(None,0.0003,2.1e-9),
'Ta':(None,0.0002,2.4e-10),'W':(None,0.000125,1.4e-9),'Re':(None,7e-10,5e-11),'Os':(None,1.5e-7,8e-9),
'Ir':(None,1e-7,6e-9),'Pt':(None,5e-7,1.7e-8),'Au':(None,4e-7,1.9e-9),'Hg':(None,8.5e-6,3.4e-9),
'Tl':(None,8.5e-5,1.9e-9),'Pb':(None,0.0014,3.1e-8),'Bi':(None,8.5e-6,1.4e-9),'Po':(None,2e-10,None),
'At':(None,3e-20,None),'Rn':(None,4e-14,None),'Fr':(None,1e-18,None),'Ra':(None,9e-12,None),
'Ac':(None,5.5e-14,None),'Th':(None,0.00096,1.1e-9),'Pa':(None,1.4e-10,None),'U':(None,0.00027,4.6e-10),
'Np':(None,3e-12,None),'Pu':(None,1e-11,None),'Am':(None,None,None),'Cm':(None,None,None),
}
SYNTH = {'Rf','Db','Sg','Bh','Hs','Mt','Ds','Rg','Cn','Nh','Fl','Mc','Lv','Ts','Og','Md','No','Lr','Bk','Cf','Es','Fm'}
ZOF = {'gold_197_placeholder':'79','oxygen_16_placeholder':'8'}

df = pd.read_csv(SRC, dtype=str, keep_default_na=False)
def blank(v): return str(v).strip() == ""

filled = {'몸_pct':0,'지각_pct':0,'태양_pct':0,'log_몸_지각':0,'log_몸_태양':0,'Z':0}
for i, r in df.iterrows():
    s = r['원소'].split('(')[0]
    t = V.get(s)
    if t:
        for col, v in zip(['몸_pct','지각_pct','태양_pct'], t):
            if blank(r[col]) and v is not None:
                df.at[i, col] = ('%g' % v)
                filled[col] += 1
    if blank(r['Z']) and s in ZOF:
        df.at[i,'Z'] = ZOF[s]; filled['Z'] += 1

def num(x):
    try: return float(x)
    except: return None
for i, r in df.iterrows():
    b, c, s = num(r['몸_pct']), num(r['지각_pct']), num(r['태양_pct'])
    if blank(r['log_몸_지각']) and b and c and b>0 and c>0:
        df.at[i,'log_몸_지각'] = ('%.15g' % math.log10(b/c)); filled['log_몸_지각'] += 1
    if blank(r['log_몸_태양']) and b and s and b>0 and s>0:
        df.at[i,'log_몸_태양'] = ('%.15g' % math.log10(b/s)); filled['log_몸_태양'] += 1

df.to_csv(OUT, index=False)
percol = (df.apply(lambda col: col.astype(str).str.strip()=="")).sum()
tot = int(percol.sum())
print(json.dumps({
  'filled': filled,
  'filled_total': int(sum(filled.values())),
  'blanks_before': 1158,
  'blanks_after': tot,
  'cols_with_blanks': int((percol>0).sum()),
  'percol': {k:int(v) for k,v in percol[percol>0].items()},
  'cells': int(df.size),
}, ensure_ascii=False, indent=1))
