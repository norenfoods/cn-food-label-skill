"""计算最大表面面积，尺寸均按对应版本扣除不可用区域后的数值输入。"""
import argparse, math
p=argparse.ArgumentParser(description="box 高 宽 深；round 高 周长；diameter 高 直径；faces 各平面面积；flat 无明确平面的平铺总面积；main 旧版主要展示面积；total 旧版无明显主面时总面积。长度cm，面积cm²。")
p.add_argument('shape',choices='box round diameter faces flat main total'.split())
p.add_argument('values',nargs='+',type=float)
p.add_argument('--mm',action='store_true',help='长度为mm，面积为mm²')
p.add_argument('--ml',type=float,help='净含量mL，不随--mm转换')
p.add_argument('--edition',choices=['2011','2025'],default='2025')
a=p.parse_args()
s=a.shape
old=a.edition=='2011'
if (old and s in ['faces','flat']) or (not old and s in ['main','total']):
    p.error('异形瓶版本不符，2011用main/total，2025用faces/flat')
if s!='faces' and len(a.values)!={'box':3,'round':2,'diameter':2}.get(s,1):
    p.error('缺少或多报尺寸，请查看 --help')
if not all(math.isfinite(v) and v>0 for v in a.values+([] if a.ml is None else [a.ml])):
    p.error('需要正的有限数值')
v=[n/(10 if s in ['box','round','diameter'] else 100) if a.mm else n for n in a.values]
if s=='box': area,expr=v[0]*max(v[1:]),f'{v[0]} × max{v[1:]}'
elif s in ['round','diameter']:
    c=v[1]*(math.pi if s=='diameter' else 1)
    area,expr=v[0]*c*.4,f'{v[0]} × {c:g}（周长）× 40%'
elif s in ['main','faces']: area,expr=max(v),f'max{v}'
else: area,expr=.4*v[0],f'{v[0]} × 40%'
area=round(area,10)
print('GB 7718—'+a.edition, '附录A' if old else '附录C',expr,'=',area,'cm²')
if old:
    print('3.9 强制内容≥1.8 mm' if area>35 else '3.9的1.8 mm条件未触发，另核小包装及专门要求')
else:
    print('2027-03-16起，第100号令第13条，先核豁免。表外强制内容≥',2.5 if area>400 else 2 if area>150 else 1.8,'mm；营养表强制内容≥1.8 mm；实际生产日期和到期日≥',2 if area<35 else 3,'mm；高宽比≤3。')
if a.ml is not None:
    print('体积净含量字符专项下限',2 if a.ml<=50 else 3 if a.ml<=200 else 4 if a.ml<=1000 else 6,'mm，与适用一般下限取严。')
