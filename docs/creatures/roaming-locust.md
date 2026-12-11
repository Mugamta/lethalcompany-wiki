# 배회 메뚜기 (Roaming Locust)

**Roaming Locust** · 주간 몬스터

떼 지어 떠다니다 다가가면 흩어집니다. 공격하지 않습니다.

## 능력치

| 항목 | 값 |
|---|---|
| 체력 (Health) | 불가 |
| 공격력 | 없음 |
| 공격 간격 | — |
| 이동속도 (m/s) | — |
| 파워 (Power level) · 최대 | 1 · 5 |
| 섬광탄·잽건 | **안 통함** |
| [레이더 점](../ship/index.md#몬스터-점-크기) (지름 m) | 없음 |

표 읽는 법은 [생명체](index.md#표-읽는-법)에 있습니다.

## 감지·추격

- 공격하지 않습니다.
- **8m 안**으로 사람이 오면 흩어지고, **14m** 밖으로 멀어지면 다시 모입니다.
- 흩어질 때 소리를 내서 [눈 없는 개](eyeless-dog.md)가 들을 수 있습니다(아래 표).
- 흩어진 동안은 스캔 (Scan) 범위가 1m라 스캔으로 잡히지 않습니다. 평소 18m.
- 죽일 수 없습니다. 떠날 시각이 되면 흩어지며 소리를 내고 **6초 뒤** 사라집니다.

## 내는 소리

눈 없는 개가 들으면 이 몬스터 쪽으로 갑니다.

| 소리 | 범위 | 크기 | 개가 바로 분노 |
|---|--:|--:|--:|
| 날갯짓 (흩어질 때) | 8m | 0.35 | 6.3m |
| 날갯짓 (떠날 때) | 6m | 0.2 | — |

- 흩어질 때 소리는 다시 모인 지 **2초가 넘었을 때만** 납니다. 그 안에 다시 흩어지면 소리가 없습니다.
- 크기 0.2는 개가 무시하는 0.25 미만이라, 떠날 때 소리는 개가 듣지 않습니다.

## 등장 확률

- **하루 동안**: 그날 한 마리 이상 나올 확률입니다. 주간 몬스터는 날씨·마감과 관계없습니다.
- **한 번 뽑을 때**: 주간 몬스터를 한 마리 뽑을 때 이 몬스터가 나올 확률입니다. (희귀도 × [시간 곡선](#시간대)) 시각에 따라 달라지면 범위로 적었습니다.
- 몬스터를 죽이지 않았다고 보고 계산했습니다. 계산 방법은 [시간대별 기대 스폰](../moons/forecast.md#계산-방법)에 있습니다.
- 표에 없는 위성에는 나오지 않습니다.

| 위성 | 하루 동안 | 한 번 뽑을 때 | 희귀도 |
|---|--:|--:|--:|
| [애더먼스](../moons/adamance.md) | 99% | 15 ~ 30% | 28 |
| [마치](../moons/march.md) | 93% | 14 ~ 34% | 39 |
| [보우](../moons/vow.md) | 92% | 14 ~ 30% | 40 |
| [익스페리멘테이션](../moons/experimentation.md) | 73% | 26 ~ 43% | 52 |
| [아터피스](../moons/artifice.md) | 71% | 26 ~ 44% | 67 |
| [어슈어런스](../moons/assurance.md) | 68% | 16 ~ 33% | 46 |

### 시각별로 이미 나왔을 확률

그 시각의 스폰 배치까지 한 마리 이상 나왔을 확률입니다. 색이 진할수록 높습니다. (주간 몬스터는 날씨·마감과 관계없습니다)

| 위성 | 08시 | 10시 | 12시 | 14시 | 16시 | 18시 | 20시 | 22시 |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| [애더먼스](../moons/adamance.md) | <span class="lc-heat" style="--p:0.72">52%</span> | <span class="lc-heat" style="--p:0.88">78%</span> | <span class="lc-heat" style="--p:0.94">89%</span> | <span class="lc-heat" style="--p:0.98">96%</span> | <span class="lc-heat" style="--p:0.99">98%</span> | <span class="lc-heat" style="--p:0.99">99%</span> | <span class="lc-heat" style="--p:1.00">99%</span> | <span class="lc-heat" style="--p:1.00">99%</span> |
| [마치](../moons/march.md) | <span class="lc-heat" style="--p:0.65">42%</span> | <span class="lc-heat" style="--p:0.86">74%</span> | <span class="lc-heat" style="--p:0.92">85%</span> | <span class="lc-heat" style="--p:0.95">91%</span> | <span class="lc-heat" style="--p:0.96">93%</span> | <span class="lc-heat" style="--p:0.96">93%</span> | <span class="lc-heat" style="--p:0.96">93%</span> | <span class="lc-heat" style="--p:0.96">93%</span> |
| [보우](../moons/vow.md) | <span class="lc-heat" style="--p:0.61">38%</span> | <span class="lc-heat" style="--p:0.82">67%</span> | <span class="lc-heat" style="--p:0.89">80%</span> | <span class="lc-heat" style="--p:0.94">89%</span> | <span class="lc-heat" style="--p:0.96">92%</span> | <span class="lc-heat" style="--p:0.96">92%</span> | <span class="lc-heat" style="--p:0.96">92%</span> | <span class="lc-heat" style="--p:0.96">92%</span> |
| [익스페리멘테이션](../moons/experimentation.md) | <span class="lc-heat" style="--p:0.56">31%</span> | <span class="lc-heat" style="--p:0.70">49%</span> | <span class="lc-heat" style="--p:0.79">62%</span> | <span class="lc-heat" style="--p:0.85">73%</span> | <span class="lc-heat" style="--p:0.85">73%</span> | <span class="lc-heat" style="--p:0.85">73%</span> | <span class="lc-heat" style="--p:0.85">73%</span> | <span class="lc-heat" style="--p:0.85">73%</span> |
| [아터피스](../moons/artifice.md) | <span class="lc-heat" style="--p:0.53">29%</span> | <span class="lc-heat" style="--p:0.74">54%</span> | <span class="lc-heat" style="--p:0.81">66%</span> | <span class="lc-heat" style="--p:0.84">71%</span> | <span class="lc-heat" style="--p:0.84">71%</span> | <span class="lc-heat" style="--p:0.84">71%</span> | <span class="lc-heat" style="--p:0.84">71%</span> | <span class="lc-heat" style="--p:0.84">71%</span> |
| [어슈어런스](../moons/assurance.md) | <span class="lc-heat" style="--p:0.83">68%</span> | <span class="lc-heat" style="--p:0.83">68%</span> | <span class="lc-heat" style="--p:0.83">68%</span> | <span class="lc-heat" style="--p:0.83">68%</span> | <span class="lc-heat" style="--p:0.83">68%</span> | <span class="lc-heat" style="--p:0.83">68%</span> | <span class="lc-heat" style="--p:0.83">68%</span> | <span class="lc-heat" style="--p:0.83">68%</span> |

시각은 스폰 배치의 곡선 시각이라 실제로 나오는 시각과 조금 다릅니다. ([그래프 읽는 법](../moons/forecast.md#그래프-읽는-법))

## 시간대

그 시각에 희귀도가 몇 %로 적용되는지입니다. (100% = 그대로, 0% = 안 나옴) 자세한 설명은 [생명체](index.md#시간대)에 있습니다.

06시 **53%**에서 올라가 16시에 가장 높고(**100%**), 22시에는 **22%**로 떨어집니다.

<svg class="lc-curve" viewBox="0 0 560 210" role="img" aria-label="시간 곡선: 6시 53%, 8시 65%, 10시 78%, 12시 90%, 14시 98%, 16시 100%, 18시 84%, 20시 54%, 22시 22%"><line class="lc-curve__grid" x1="46" x2="544" y1="176.0" y2="176.0"/><text class="lc-curve__tick" x="40" y="180.0" text-anchor="end">0%</text><line class="lc-curve__grid" x1="46" x2="544" y1="95.0" y2="95.0"/><text class="lc-curve__tick" x="40" y="99.0" text-anchor="end">50%</text><line class="lc-curve__base" x1="46" x2="544" y1="14.0" y2="14.0"/><text class="lc-curve__tick" x="40" y="18.0" text-anchor="end">100%</text><text class="lc-curve__tick" x="46.0" y="198" text-anchor="middle">06시</text><text class="lc-curve__tick" x="108.2" y="198" text-anchor="middle">08시</text><text class="lc-curve__tick" x="170.5" y="198" text-anchor="middle">10시</text><text class="lc-curve__tick" x="232.8" y="198" text-anchor="middle">12시</text><text class="lc-curve__tick" x="295.0" y="198" text-anchor="middle">14시</text><text class="lc-curve__tick" x="357.2" y="198" text-anchor="middle">16시</text><text class="lc-curve__tick" x="419.5" y="198" text-anchor="middle">18시</text><text class="lc-curve__tick" x="481.8" y="198" text-anchor="middle">20시</text><text class="lc-curve__tick" x="544.0" y="198" text-anchor="middle">22시</text><line class="lc-curve__leave" x1="471.9" x2="471.9" y1="14" y2="176"/><text class="lc-curve__note" x="466.9" y="26" text-anchor="end">19:41 떠남</text><polyline class="lc-curve__line" points="46.0,90.1 108.2,70.7 170.5,49.6 232.8,30.2 295.0,17.2 357.2,14.0 419.5,39.9 481.8,88.5 544.0,140.4"/><g class="lc-curve__pt"><title>06시: 53%</title><circle class="lc-curve__hit" cx="46.0" cy="90.1" r="11"/><circle class="lc-curve__dot" cx="46.0" cy="90.1" r="4"/></g><g class="lc-curve__pt"><title>08시: 65%</title><circle class="lc-curve__hit" cx="108.2" cy="70.7" r="11"/><circle class="lc-curve__dot" cx="108.2" cy="70.7" r="4"/></g><g class="lc-curve__pt"><title>10시: 78%</title><circle class="lc-curve__hit" cx="170.5" cy="49.6" r="11"/><circle class="lc-curve__dot" cx="170.5" cy="49.6" r="4"/></g><g class="lc-curve__pt"><title>12시: 90%</title><circle class="lc-curve__hit" cx="232.8" cy="30.2" r="11"/><circle class="lc-curve__dot" cx="232.8" cy="30.2" r="4"/></g><g class="lc-curve__pt"><title>14시: 98%</title><circle class="lc-curve__hit" cx="295.0" cy="17.2" r="11"/><circle class="lc-curve__dot" cx="295.0" cy="17.2" r="4"/></g><g class="lc-curve__pt"><title>16시: 100%</title><circle class="lc-curve__hit" cx="357.2" cy="14.0" r="11"/><circle class="lc-curve__dot" cx="357.2" cy="14.0" r="4"/></g><g class="lc-curve__pt"><title>18시: 84%</title><circle class="lc-curve__hit" cx="419.5" cy="39.9" r="11"/><circle class="lc-curve__dot" cx="419.5" cy="39.9" r="4"/></g><g class="lc-curve__pt"><title>20시: 54%</title><circle class="lc-curve__hit" cx="481.8" cy="88.5" r="11"/><circle class="lc-curve__dot" cx="481.8" cy="88.5" r="4"/></g><g class="lc-curve__pt"><title>22시: 22%</title><circle class="lc-curve__hit" cx="544.0" cy="140.4" r="11"/><circle class="lc-curve__dot" cx="544.0" cy="140.4" r="4"/></g></svg>

??? note "시각별 값"

    | 06시 | 08시 | 10시 | 12시 | 14시 | 16시 | 18시 | 20시 | 22시 | 떠남 |
    |--:|--:|--:|--:|--:|--:|--:|--:|--:|---|
    | 53% | 65% | 78% | 90% | 98% | 100% | 84% | 54% | 22% | 19:41 |

주간 몬스터는 "떠남" 시각이 지나면 떠나고, 그 뒤로는 스폰되지도 않습니다.

## 관련 문서

- [생명체 전체 비교](index.md)
- [감지·추격](detection.md)
- [체력·공격·상태](combat.md)
