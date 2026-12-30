"""Recompute the thresholds on the 30 December Chinese edition, offline."""
from statistics import median
from math import isclose

def calculations():
    # Conditional scenarios use published rounded inputs. Monetary units are CNY.
    def pct(v):
        return round((v - 1) * 100, 2)

    gap = 41607 - 38630
    dec_rail, dec_air = 3.23, 6060.2
    rail = 45 + dec_rail
    air = (71660.3 + dec_air) / 10000
    small = 720.12 * 1.3451
    pc = 856.92 * 1.0964
    return {
        '01 门店差、每季相对净增下限（5 季）': (gap, gap // 5 + 1),
        '02 门店半年净增延续至 2027 年末，约': 64000 + (64000 - 59823) * 3,
        '03 前作差冠军，亿元': round(26.06 - 21.64, 2),
        '04 四届中位数（亿元）、目标增幅（%）': (median([67.58,80.16,95.10,57.52]),pct(75/57.52)),
        '05 距 80% 的百分点': round(80 - 72.6, 1),
        '06 超过 20 万辆最少再出口、相对增幅（%）': (200001-172834,pct(200001/172834)),
        '07 节省到 45 分钟的秒数、速度提升（%）': (3026-2700,pct(3026/2700)),
        '08 已定三队中中国的排名次序、晋级席位': (sorted([8,14,19]).index(19)+1,2),
        '09 距 5 亿的增幅（%）、一年所需季均复合增幅（%）': (pct(5/4.19),pct((5/4.19)**.25)),
        '10 距 60% 的百分点、按上期速度所需月数': (round(60-50.6,1),round((60-50.6)/(7.7/9),1)),
        '11 同增速情景（亿元）、小程序追平所需增幅（%）': (round(small,2),round(pc,2),pct(pc/720.12)),
        '12 需增加的并发人数、相对增幅（%）': (45000001-43505724,pct(45000001/43505724)),
        '13 降至 15000 元的价差、降幅（%）': (15999-15000,-pct(15000/15999)),
        '14 超过 IDC 预测的最低差额，台': 10000001-9900000,
        '15 补齐十二月、延续增速情景，亿人次': (round(rail,2),round(rail*1.051,2)),
        '16 补齐十二月、延续增速情景，亿人次': (round(air,5),round(air*1.01,2)),
        '17 需多发射次数、增幅（%）': (110-99,pct(110/99)),
        '18 过关里程碑': '嫦娥七号着陆器在月球南极地区成功软着陆',
    }

if __name__ == '__main__':
    rows=calculations()
    assert len(rows)==18 and isclose(856.92-720.12,136.8)
    for label, result in rows.items():
        print(label, result)
