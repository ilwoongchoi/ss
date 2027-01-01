import numpy as np
G=6.674e-11; c=3e8; h=6.626e-34; kB=1.381e-23; sb=5.67e-8; NA=6.022e23
m=70.0; M_E=5.972e24; AU=1.496e11
print('== 중력 ==')
print('g at 1 m:',f'{G*m/1**2:.3e}','m/s2')
print('g at 1 AU:',f'{G*m/AU**2:.3e}','m/s2')
print('g at 1 ly:',f'{G*m/(9.461e15)**2:.3e}')
print('질량비 m/M_E:',f'{m/M_E:.3e}')
H8=8.1e9*m
print('인류 8.1e9명 총질량',f'{H8:.3e}','kg; g at 1AU',f'{G*H8/AU**2:.3e}','; 태양대비',f'{G*H8/AU**2/5.93e-3:.2e}')
print('인류 총질량 / 지구:',f'{H8/M_E:.3e}')
print()
print('== 중력파 ==')
Q=m*0.25; w=2*np.pi*1.0; Q3=Q*w**3
L=(G/c**5)*Q3**2
print('걷기 1 Hz 사중극자 L_GW:',f'{L:.2e}','W; 1년 에너지',f'{L*3.15e7:.2e}','J')
print()
print('== 열·광자 ==')
T=310.0; A=1.8
P=sb*T**4*A
print('복사출력',f'{P:.0f}','W, 대사 100 W, 순',f'{P-100:.0f}','W')
# 광자수 플럭스: n = 1.5205e15 * T^3 (m^-2 s^-1)
n=1.5205e15*T**3
print('단위면적 광자수',f'{n:.3e}','/m2/s; 전신',f'{n*A:.3e}','/s')
print('광자당 평균에너지',f'{P/(n*A):.3e}','J =',f'{P/(n*A)/1.602e-19:.4f}','eV, 파장',f'{h*c/(P/(n*A))*1e6:.1f}','um')
dS=(100/T)
print('엔트로피 생성',f'{dS:.3f}','W/K; 하루',f'{dS*86400:.0f}','J/K')
print()
print('== 분자 ==')
co2=1000/44*NA
print('CO2 1 kg/day =',f'{co2:.3e}','분자/day =',f'{co2/86400:.3e}','/s; 탄소 1개당 7.65 MeV 삼중알파')
o2=840/32*NA
print('O2 0.84 kg/day =',f'{o2:.3e}','분자/day')
atoms=m/12*NA  # crude mean molar mass
print('원자수(평균 12 g/mol 가정)',f'{atoms:.2e}')
print('핵자수',f'{m/1.6726e-27:.3e}')
print()
print('== 뉴트리노 ==')
f_nu=6.5e10 # /cm2/s
Area=0.6*1e4 # cm2
print('몸 통과',f'{f_nu*Area:.3e}','/s; 하루',f'{f_nu*Area*86400:.3e}')
print('상호작용 확률 sigma~1e-43 cm2 x 1e24 cm-3 x 0.3 m:',f'{1e-43*1e24*30:.1e}')
print()
print('== 위치 ==')
lat=[('적도 0도',0),('영국 51.5도',51.5),('극 90도',90)]
for nm,phi in lat:
    v=465.3*np.cos(np.radians(phi))
    g=9.780327*(1+0.0053024*np.sin(np.radians(phi))**2-0.0000058*np.sin(np.radians(2*phi))**2)
    print(f'{nm}: 자전속도 {v:.1f} m/s, g={g:.5f}, 시간팽창 v2/2c2={v*v/(2*c*c):.2e}, 원심가속 {v*v/6.371e6:.5f}')
print('궤도 29.78 km/s:',f'{(29780**2/(2*c*c)):.2e}','; 운동E',f'{0.5*m*29780**2:.3e}','J')
print('CMB 정지계 370 km/s:',f'{0.5*m*370000**2:.3e}','J')
print('고도 10 km: g 감소',f'{2*1e4/6.371e6*100:.2f}','%')
print()
print('== 몸 기관 앵커 ==')
print('혈액 Fe 4 g 중 Hb-Fe 2.7 g -> Fe 원자',f'{2.7/55.85*NA:.2e}')
print('뼈 Ca 1.0 kg -> Ca 원자',f'{1000/40.08*NA:.2e}')
print('갑상선 I 15 mg -> 요오드 원자',f'{0.015/126.9*NA:.2e}')
print('신장 여과 180 L/day')
print('폐 O2 550 L/day =',f'{550/24.5:.1f}','mol')
print('위 pH1.5 = H+ 3.2e-2 M, 1 L 위액 H+',f'{0.032*NA:.2e}')
print('뉴런 8.6e10, 뇌 20 W =',f'{20/8.6e10*1e3:.4f}','mW/뉴런')
print('게놈 3.1e9 bp =',f'{3.1e9*2/8/1e6:.1f}','MB =',f'{3.1e9*2:.2e}','bit')
