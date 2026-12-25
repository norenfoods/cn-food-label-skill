"""GB 12904—2008 EAN-13 标称尺寸，不代替实测。"""
import argparse, re
p=argparse.ArgumentParser()
p.add_argument('gtin')
p.add_argument('--factor',type=float,required=True)
a=p.parse_args()
if not re.fullmatch('[0-9]{13}',a.gtin): p.error('需13位数字，保留前导零')
if sum(int(c)*(1 if i%2==0 else 3) for i,c in enumerate(a.gtin))%10:p.error('校验位错误')
k=a.factor
if not .8<=k<=2:p.error('放大系数超出0.80至2.00')
print('校验位通过，单位mm。')
for key,x in [('X',.33),('左静区下限',3.63),('右静区下限',2.31),('含静区总宽',37.29),('普通条高',22.85),('总高',25.93),('识读数字高',2.75)]:
    print(key,round(k*x,5))
