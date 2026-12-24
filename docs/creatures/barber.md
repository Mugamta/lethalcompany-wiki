# 이발사 (Barber)

**Barber** · 실내 몬스터

음악 박자에 맞춰 가장 가까운 사람 쪽으로 점프합니다.

## 능력치

| 항목 | 값 |
|---|---|
| 체력 (Health) | 불가 |
| 공격력 | 즉사 |
| 공격 간격 | 1초 |
| 이동속도 (m/s) | 박자마다 점프 21 |
| 파워 (Power level) · 최대 | 1 · 1 |
| 섬광탄·잽건 | 통함 |
| [레이더 점](../ship/index.md#몬스터-점-크기) (지름 m) | 1.19 |

표 읽는 법은 [생명체](index.md#표-읽는-법)에 있습니다.

## 감지·추격

- 시야(120° / 40m)에 보이는 가장 가까운 플레이어 쪽으로, 박자에 맞춰 움직입니다.
- 안 보인 지 6박자가 지나면 돌아다니며 찾습니다.

## 박자와 이동 (에셋 값)

- 박자마다 0.21초 동안 21m/s로 뛰어 약 **4.4m**씩 움직입니다.
- **대상에게 곧장 뛰지 않습니다.**
    - 목적지 = 대상 발밑에서 무작위 수평 방향으로, 지금 이발사와 대상 사이 거리만큼 떨어진 지점(벽에 걸리면 벽까지)
    - 그래서 멀리 있을 때는 엉뚱한 쪽으로 뛰기도 하고, 가까워질수록 대상 쪽으로 모입니다.
- **박자 간격**은 하루가 지날수록 짧아집니다. 아침 **2.75초** → 하루 끝 **1.25초**. 매 시각이 바뀔 때 다시 계산합니다.
- 이발사가 여럿이면 한 마리가 박자를 맡고, 모두 같은 박자에 움직입니다.
- 기절하면 뛰지 않습니다.

## 보이는 거리

- **7m 밖에서는 안 보입니다.** 5m에서 7m 사이에서 점점 드러나고, 5m 안이면 다 보입니다.
- 9~15m 거리에 있으면 공포가 조금씩 오릅니다.

## 공격

- 닿으면 **즉사**합니다(가위로 자름). 시체 (Body)는 위로 튕겨 오릅니다.
- 뛰는 모습을 6m 안에서 보면 공포가 크게 오릅니다.
- 한 번 자르고 1초 동안은 다시 자르지 않습니다. 자르면 다음 박자가 2초 늦어집니다.

## 여러 명일 때

- 시야(120° / 40m) 안에서 **가장 가까운 사람**을 노립니다. 다른 사람이 5m 넘게 더 가까워야 바뀝니다.
- 아무도 안 보여도 **6박자** 동안은 하던 대상 쪽으로 계속 갑니다. 그 뒤에는 돌아다니며 찾습니다.
- 가위는 대상이 아니어도 닿은 사람 누구에게나 휘두릅니다.

## 등장 확률

- **하루 동안**: 그날 한 마리 이상 나올 확률입니다. 마감 첫날(D-3) ~ 마감날(D-0) 범위이며, 마감이 가까울수록 높습니다.
- **한 번 뽑을 때**: 실내 몬스터를 한 마리 뽑을 때 이 몬스터가 나올 확률입니다. (희귀도 × [시간 곡선](#시간대)) 시각에 따라 달라지면 범위로 적었습니다.
- 몬스터를 죽이지 않았다고 보고 계산했습니다. 계산 방법은 [시간대별 기대 스폰](../moons/forecast.md#계산-방법)에 있습니다.
- 표에 없는 위성에는 나오지 않습니다.

| 위성 | 하루 동안 | 하루 동안 (일식) | 한 번 뽑을 때 | 희귀도 |
|---|--:|--:|--:|--:|
| [엠브리온](../moons/embrion.md) | 27 ~ 31% | 54 ~ 55% | 0 ~ 11% | 36 |
| [다인](../moons/dine.md) | 20 ~ 22% | 55 ~ 56% | 0 ~ 12% | 11 |
| [렌드](../moons/rend.md) | 5 ~ 6% | 16 ~ 18% | 0 ~ 3% | 11 |
| [보우](../moons/vow.md) | 5 ~ 6% | 14% | 0 ~ 4% | 14 |
| [아터피스](../moons/artifice.md) | 4 ~ 6% | 24% | 0 ~ 4% | 43 |
| [어슈어런스](../moons/assurance.md) | 1 ~ 2% | 2 ~ 3% | 0 ~ 1% | 3 |
| [애더먼스](../moons/adamance.md) | 1% | 29 ~ 30% | 0 ~ 3% | 14 |

### 시각별로 이미 나왔을 확률

그 시각의 스폰 배치까지 한 마리 이상 나왔을 확률입니다. 색이 진할수록 높습니다. (일식 아님, 마감 첫날(D-3) 기준)

| 위성 | 06시 | 08시 | 10시 | 12시 | 14시 | 16시 | 18시 | 20시 | 22시 |
|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| [엠브리온](../moons/embrion.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.10">1%</span> | <span class="lc-heat" style="--p:0.36">13%</span> | <span class="lc-heat" style="--p:0.46">21%</span> | <span class="lc-heat" style="--p:0.48">23%</span> | <span class="lc-heat" style="--p:0.50">25%</span> | <span class="lc-heat" style="--p:0.52">27%</span> | <span class="lc-heat" style="--p:0.52">27%</span> | <span class="lc-heat" style="--p:0.52">27%</span> |
| [다인](../moons/dine.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.20">4%</span> | <span class="lc-heat" style="--p:0.23">5%</span> | <span class="lc-heat" style="--p:0.27">8%</span> | <span class="lc-heat" style="--p:0.35">12%</span> | <span class="lc-heat" style="--p:0.42">18%</span> | <span class="lc-heat" style="--p:0.44">20%</span> | <span class="lc-heat" style="--p:0.44">20%</span> | <span class="lc-heat" style="--p:0.44">20%</span> |
| [렌드](../moons/rend.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.03">1% 미만</span> | <span class="lc-heat" style="--p:0.09">1%</span> | <span class="lc-heat" style="--p:0.14">2%</span> | <span class="lc-heat" style="--p:0.19">4%</span> | <span class="lc-heat" style="--p:0.22">5%</span> | <span class="lc-heat" style="--p:0.23">5%</span> | <span class="lc-heat" style="--p:0.23">5%</span> | <span class="lc-heat" style="--p:0.23">5%</span> |
| [보우](../moons/vow.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.06">1% 미만</span> | <span class="lc-heat" style="--p:0.13">2%</span> | <span class="lc-heat" style="--p:0.18">3%</span> | <span class="lc-heat" style="--p:0.22">5%</span> | <span class="lc-heat" style="--p:0.23">5%</span> | <span class="lc-heat" style="--p:0.23">5%</span> | <span class="lc-heat" style="--p:0.23">5%</span> |
| [아터피스](../moons/artifice.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.04">1% 미만</span> | <span class="lc-heat" style="--p:0.08">1%</span> | <span class="lc-heat" style="--p:0.13">2%</span> | <span class="lc-heat" style="--p:0.18">3%</span> | <span class="lc-heat" style="--p:0.20">4%</span> | <span class="lc-heat" style="--p:0.21">4%</span> | <span class="lc-heat" style="--p:0.21">4%</span> |
| [어슈어런스](../moons/assurance.md) | <span class="lc-heat" style="--p:0.06">1% 미만</span> | <span class="lc-heat" style="--p:0.08">1%</span> | <span class="lc-heat" style="--p:0.09">1%</span> | <span class="lc-heat" style="--p:0.11">1%</span> | <span class="lc-heat" style="--p:0.11">1%</span> | <span class="lc-heat" style="--p:0.11">1%</span> | <span class="lc-heat" style="--p:0.11">1%</span> | <span class="lc-heat" style="--p:0.11">1%</span> | <span class="lc-heat" style="--p:0.11">1%</span> |
| [애더먼스](../moons/adamance.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.03">1% 미만</span> | <span class="lc-heat" style="--p:0.04">1% 미만</span> | <span class="lc-heat" style="--p:0.08">1%</span> | <span class="lc-heat" style="--p:0.08">1%</span> | <span class="lc-heat" style="--p:0.08">1%</span> |

시각은 스폰 배치의 곡선 시각이라 실제로 나오는 시각과 조금 다릅니다. ([그래프 읽는 법](../moons/forecast.md#그래프-읽는-법))

## 시간대

그 시각에 희귀도가 몇 %로 적용되는지입니다. (100% = 그대로, 0% = 안 나옴) 자세한 설명은 [생명체](index.md#시간대)에 있습니다.

늦을수록 낮아져 22시에는 **2%**입니다.

<svg class="lc-curve" viewBox="0 0 560 210" role="img" aria-label="시간 곡선: 6시 100%, 8시 79%, 10시 61%, 12시 45%, 14시 32%, 16시 21%, 18시 12%, 20시 6%, 22시 2%"><line class="lc-curve__grid" x1="46" x2="544" y1="176.0" y2="176.0"/><text class="lc-curve__tick" x="40" y="180.0" text-anchor="end">0%</text><line class="lc-curve__grid" x1="46" x2="544" y1="95.0" y2="95.0"/><text class="lc-curve__tick" x="40" y="99.0" text-anchor="end">50%</text><line class="lc-curve__base" x1="46" x2="544" y1="14.0" y2="14.0"/><text class="lc-curve__tick" x="40" y="18.0" text-anchor="end">100%</text><text class="lc-curve__tick" x="46.0" y="198" text-anchor="middle">06시</text><text class="lc-curve__tick" x="108.2" y="198" text-anchor="middle">08시</text><text class="lc-curve__tick" x="170.5" y="198" text-anchor="middle">10시</text><text class="lc-curve__tick" x="232.8" y="198" text-anchor="middle">12시</text><text class="lc-curve__tick" x="295.0" y="198" text-anchor="middle">14시</text><text class="lc-curve__tick" x="357.2" y="198" text-anchor="middle">16시</text><text class="lc-curve__tick" x="419.5" y="198" text-anchor="middle">18시</text><text class="lc-curve__tick" x="481.8" y="198" text-anchor="middle">20시</text><text class="lc-curve__tick" x="544.0" y="198" text-anchor="middle">22시</text><polyline class="lc-curve__line" points="46.0,14.0 108.2,48.0 170.5,77.2 232.8,103.1 295.0,124.2 357.2,142.0 419.5,156.6 481.8,166.3 544.0,172.8"/><g class="lc-curve__pt"><title>06시: 100%</title><circle class="lc-curve__hit" cx="46.0" cy="14.0" r="11"/><circle class="lc-curve__dot" cx="46.0" cy="14.0" r="4"/></g><g class="lc-curve__pt"><title>08시: 79%</title><circle class="lc-curve__hit" cx="108.2" cy="48.0" r="11"/><circle class="lc-curve__dot" cx="108.2" cy="48.0" r="4"/></g><g class="lc-curve__pt"><title>10시: 61%</title><circle class="lc-curve__hit" cx="170.5" cy="77.2" r="11"/><circle class="lc-curve__dot" cx="170.5" cy="77.2" r="4"/></g><g class="lc-curve__pt"><title>12시: 45%</title><circle class="lc-curve__hit" cx="232.8" cy="103.1" r="11"/><circle class="lc-curve__dot" cx="232.8" cy="103.1" r="4"/></g><g class="lc-curve__pt"><title>14시: 32%</title><circle class="lc-curve__hit" cx="295.0" cy="124.2" r="11"/><circle class="lc-curve__dot" cx="295.0" cy="124.2" r="4"/></g><g class="lc-curve__pt"><title>16시: 21%</title><circle class="lc-curve__hit" cx="357.2" cy="142.0" r="11"/><circle class="lc-curve__dot" cx="357.2" cy="142.0" r="4"/></g><g class="lc-curve__pt"><title>18시: 12%</title><circle class="lc-curve__hit" cx="419.5" cy="156.6" r="11"/><circle class="lc-curve__dot" cx="419.5" cy="156.6" r="4"/></g><g class="lc-curve__pt"><title>20시: 6%</title><circle class="lc-curve__hit" cx="481.8" cy="166.3" r="11"/><circle class="lc-curve__dot" cx="481.8" cy="166.3" r="4"/></g><g class="lc-curve__pt"><title>22시: 2%</title><circle class="lc-curve__hit" cx="544.0" cy="172.8" r="11"/><circle class="lc-curve__dot" cx="544.0" cy="172.8" r="4"/></g></svg>

??? note "시각별 값"

    | 06시 | 08시 | 10시 | 12시 | 14시 | 16시 | 18시 | 20시 | 22시 |
    |--:|--:|--:|--:|--:|--:|--:|--:|--:|
    | 100% | 79% | 61% | 45% | 32% | 21% | 12% | 6% | 2% |

## 관련 문서

- [생명체 전체 비교](index.md)
- [감지·추격](detection.md)
- [체력·공격·상태](combat.md)
