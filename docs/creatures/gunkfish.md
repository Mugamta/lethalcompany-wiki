# 늪지 점액괴어 (Backwater Gunkfish)

**Backwater Gunkfish** · 실내 몬스터

늪 (Quicksand)이나 물속에 위장해 있다가, 가까이 오거나 맞으면 튀어나와 돌진합니다.

## 능력치

| 항목 | 값 |
|---|---|
| 체력 (Health) | 4* |
| 공격력 | — |
| 공격 간격 | — |
| 이동속도 (m/s) | 0 → 5.5 · 위장 해제 돌진 |
| 파워 (Power level) · 최대 | 0.5 · 6 |
| 섬광탄·잽건 | 통함 |
| [레이더 점](../ship/index.md#몬스터-점-크기) (지름 m) | 0.63 |
| 상태 번호 | 0 숨을 곳으로 이동 · 1 위장 |

표 읽는 법은 [생명체](index.md#표-읽는-법)에 있습니다.

## 감지·추격

- 시야 110° / 25m (7m 무관)
- 위장 중 1.5m 안으로 다가가거나(땅에 서 있고 벽이 없을 때) 때리면 튀어나와 돌진합니다.
- 숨을 곳으로 가는 중에 사람(110° / 25m)이 0.35초 보이면 그 자리에서 바로 위장합니다.

## 튀어나오면

- 대상 쪽으로 11m/s로 돌진하며 초당 12씩 느려집니다.
- 돌진하면서 **침을 뱉습니다.** 앞쪽 5m·반지름 2.5m 안에 있는 사람(벽이 없거나 2.5m 안)이 맞습니다.
    - 맞으면 헬멧에 침이 묻어 화면이 가려집니다.
    - 그 사람 앞 4.5m 바닥에 **점액 4군데**가 생깁니다. 밟으면 미끄러집니다.
    - 피해는 없습니다.
- 그 뒤 약 10초 동안 달아나며 점액을 남깁니다. 초당 5씩 빨라져 최대 11m/s입니다.
- 맞았을 때도 바로 위장을 풀고 똑같이 달아납니다.
- 평소 움직일 때는 1.15에서 최대 5.5m/s입니다.

## 숨는 곳

- 노릴 사람이 없으면 28m 안의 **폐기물 (Scrap) 근처**(2~6m 떨어진 곳)를 골라 숨습니다. 폐기물을 주우러 다가가면 마주치기 쉽습니다.
- 노릴 사람이 있으면 그 사람 근처 노드(8m 넘게 떨어진 곳)에 숨습니다. 그 사람이 35m 넘게 멀어지면 다시 고릅니다.
- 침을 뱉은 뒤에는 그 사람에게서 먼 곳에 숨습니다. 그 사람이 8m 안으로 오면 다시 고릅니다.

## 점액

- 달아나는 동안(튀어나오거나 맞은 뒤 10초) 지나간 자리에 2.15m마다 **점액**을 남깁니다. 평소에는 남기지 않습니다.
- 점액 2.55m 안을 밟으면 **미끄러집니다.** 가운데일수록 많이 미끄러집니다.
- 공중에 있거나, 물속에서 웅크리고 있으면 미끄러지지 않습니다.

## 체력 판정

- 체력이 **0 미만**이 되어야 죽습니다. 0이면 살아 있습니다.
- 체력 4이므로 삽(1)으로는 다섯 번 때려야 합니다.

## 여러 명일 때

- 위장 중 벽 없이 9m 안에 사람이 있고 그중 누군가 5m 안이면 게이지가 찹니다. 10이 되면 튀어나옵니다.
    - **9m 안 인원수만큼 빨리 찹니다.** 혼자면 10초, 둘이면 5초, 셋이면 약 3.3초.
- 숨을 곳·도망칠 곳은 **가장 가까운 사람** 기준으로 정합니다. 다른 사람이 4m 넘게 더 가까워야 바뀝니다.
- 위장한 채 30초가 지나면, 가장 가까운 사람도 30m 넘게 떨어져 있을 때만 자리를 옮깁니다.

## 등장 확률

- **하루 동안**: 그날 한 마리 이상 나올 확률입니다. 마감 첫날(D-3) ~ 마감날(D-0) 범위이며, 마감이 가까울수록 높습니다.
- **한 번 뽑을 때**: 실내 몬스터를 한 마리 뽑을 때 이 몬스터가 나올 확률입니다. (희귀도 × [시간 곡선](#시간대)) 시각에 따라 달라지면 범위로 적었습니다.
- 몬스터를 죽이지 않았다고 보고 계산했습니다. 계산 방법은 [시간대별 기대 스폰](../moons/forecast.md#계산-방법)에 있습니다.
- 표에 없는 위성에는 나오지 않습니다.

| 위성 | 하루 동안 | 하루 동안 (일식) | 한 번 뽑을 때 | 희귀도 |
|---|--:|--:|--:|--:|
| [마치](../moons/march.md) | 86 ~ 87% | 88% | 15 ~ 19% | 65 |
| [타이탄](../moons/titan.md) | 76% | 76 ~ 77% | 8 ~ 10% | 57 |
| [오펜스](../moons/offense.md) | 46 ~ 47% | 48 ~ 49% | 6 ~ 7% | 16 |
| [애더먼스](../moons/adamance.md) | 38 ~ 39% | 44% | 3% | 17 |
| [아터피스](../moons/artifice.md) | 28 ~ 31% | 34% | 3 ~ 4% | 49 |
| [보우](../moons/vow.md) | 26 ~ 27% | 28 ~ 29% | 4 ~ 6% | 19 |
| [어슈어런스](../moons/assurance.md) | 13 ~ 14% | 14% | 2 ~ 3% | 10 |
| [렌드](../moons/rend.md) | 13 ~ 14% | 15 ~ 16% | 1 ~ 2% | 8 |
| [다인](../moons/dine.md) | 9 ~ 11% | 16% | 1 ~ 2% | 2 |
| [익스페리멘테이션](../moons/experimentation.md) | 3% | 3 ~ 4% | 0 ~ 1% | 2 |

### 시각별로 이미 나왔을 확률

그 시각의 스폰 배치까지 한 마리 이상 나왔을 확률입니다. 색이 진할수록 높습니다. (일식 아님, 마감 첫날(D-3) 기준)

| 위성 | 06시 | 08시 | 10시 | 12시 | 14시 | 16시 | 18시 | 20시 | 22시 |
|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| [마치](../moons/march.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.10">1%</span> | <span class="lc-heat" style="--p:0.25">6%</span> | <span class="lc-heat" style="--p:0.44">20%</span> | <span class="lc-heat" style="--p:0.65">42%</span> | <span class="lc-heat" style="--p:0.82">67%</span> | <span class="lc-heat" style="--p:0.91">83%</span> | <span class="lc-heat" style="--p:0.93">86%</span> | <span class="lc-heat" style="--p:0.93">86%</span> |
| [타이탄](../moons/titan.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.26">7%</span> | <span class="lc-heat" style="--p:0.48">23%</span> | <span class="lc-heat" style="--p:0.66">44%</span> | <span class="lc-heat" style="--p:0.81">65%</span> | <span class="lc-heat" style="--p:0.87">76%</span> | <span class="lc-heat" style="--p:0.87">76%</span> | <span class="lc-heat" style="--p:0.87">76%</span> | <span class="lc-heat" style="--p:0.87">76%</span> |
| [오펜스](../moons/offense.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.13">2%</span> | <span class="lc-heat" style="--p:0.32">10%</span> | <span class="lc-heat" style="--p:0.51">26%</span> | <span class="lc-heat" style="--p:0.64">41%</span> | <span class="lc-heat" style="--p:0.68">46%</span> | <span class="lc-heat" style="--p:0.68">46%</span> | <span class="lc-heat" style="--p:0.68">46%</span> |
| [애더먼스](../moons/adamance.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.04">1% 미만</span> | <span class="lc-heat" style="--p:0.12">2%</span> | <span class="lc-heat" style="--p:0.27">7%</span> | <span class="lc-heat" style="--p:0.60">36%</span> | <span class="lc-heat" style="--p:0.62">38%</span> |
| [아터피스](../moons/artifice.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.08">1%</span> | <span class="lc-heat" style="--p:0.15">2%</span> | <span class="lc-heat" style="--p:0.22">5%</span> | <span class="lc-heat" style="--p:0.32">10%</span> | <span class="lc-heat" style="--p:0.42">17%</span> | <span class="lc-heat" style="--p:0.48">23%</span> | <span class="lc-heat" style="--p:0.53">28%</span> |
| [보우](../moons/vow.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.10">1%</span> | <span class="lc-heat" style="--p:0.20">4%</span> | <span class="lc-heat" style="--p:0.33">11%</span> | <span class="lc-heat" style="--p:0.49">24%</span> | <span class="lc-heat" style="--p:0.51">26%</span> | <span class="lc-heat" style="--p:0.51">26%</span> | <span class="lc-heat" style="--p:0.51">26%</span> |
| [어슈어런스](../moons/assurance.md) | <span class="lc-heat" style="--p:0.11">1%</span> | <span class="lc-heat" style="--p:0.17">3%</span> | <span class="lc-heat" style="--p:0.23">5%</span> | <span class="lc-heat" style="--p:0.28">8%</span> | <span class="lc-heat" style="--p:0.31">10%</span> | <span class="lc-heat" style="--p:0.34">12%</span> | <span class="lc-heat" style="--p:0.36">13%</span> | <span class="lc-heat" style="--p:0.36">13%</span> | <span class="lc-heat" style="--p:0.36">13%</span> |
| [렌드](../moons/rend.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.03">1% 미만</span> | <span class="lc-heat" style="--p:0.09">1%</span> | <span class="lc-heat" style="--p:0.17">3%</span> | <span class="lc-heat" style="--p:0.23">5%</span> | <span class="lc-heat" style="--p:0.29">8%</span> | <span class="lc-heat" style="--p:0.34">11%</span> | <span class="lc-heat" style="--p:0.35">13%</span> | <span class="lc-heat" style="--p:0.36">13%</span> |
| [다인](../moons/dine.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.10">1%</span> | <span class="lc-heat" style="--p:0.13">2%</span> | <span class="lc-heat" style="--p:0.17">3%</span> | <span class="lc-heat" style="--p:0.20">4%</span> | <span class="lc-heat" style="--p:0.27">7%</span> | <span class="lc-heat" style="--p:0.29">9%</span> | <span class="lc-heat" style="--p:0.30">9%</span> | <span class="lc-heat" style="--p:0.30">9%</span> |
| [익스페리멘테이션](../moons/experimentation.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.03">1% 미만</span> | <span class="lc-heat" style="--p:0.09">1%</span> | <span class="lc-heat" style="--p:0.15">2%</span> | <span class="lc-heat" style="--p:0.17">3%</span> | <span class="lc-heat" style="--p:0.18">3%</span> | <span class="lc-heat" style="--p:0.18">3%</span> | <span class="lc-heat" style="--p:0.18">3%</span> | <span class="lc-heat" style="--p:0.18">3%</span> |

시각은 스폰 배치의 곡선 시각이라 실제로 나오는 시각과 조금 다릅니다. ([그래프 읽는 법](../moons/forecast.md#그래프-읽는-법))

## 시간대

그 시각에 희귀도가 몇 %로 적용되는지입니다. (100% = 그대로, 0% = 안 나옴) 자세한 설명은 [생명체](index.md#시간대)에 있습니다.

늦을수록 낮아져 22시에는 **82%**입니다.

<svg class="lc-curve" viewBox="0 0 560 210" role="img" aria-label="시간 곡선: 6시 100%, 8시 100%, 10시 100%, 12시 100%, 14시 99%, 16시 97%, 18시 95%, 20시 90%, 22시 82%"><line class="lc-curve__grid" x1="46" x2="544" y1="176.0" y2="176.0"/><text class="lc-curve__tick" x="40" y="180.0" text-anchor="end">0%</text><line class="lc-curve__grid" x1="46" x2="544" y1="95.0" y2="95.0"/><text class="lc-curve__tick" x="40" y="99.0" text-anchor="end">50%</text><line class="lc-curve__base" x1="46" x2="544" y1="14.0" y2="14.0"/><text class="lc-curve__tick" x="40" y="18.0" text-anchor="end">100%</text><text class="lc-curve__tick" x="46.0" y="198" text-anchor="middle">06시</text><text class="lc-curve__tick" x="108.2" y="198" text-anchor="middle">08시</text><text class="lc-curve__tick" x="170.5" y="198" text-anchor="middle">10시</text><text class="lc-curve__tick" x="232.8" y="198" text-anchor="middle">12시</text><text class="lc-curve__tick" x="295.0" y="198" text-anchor="middle">14시</text><text class="lc-curve__tick" x="357.2" y="198" text-anchor="middle">16시</text><text class="lc-curve__tick" x="419.5" y="198" text-anchor="middle">18시</text><text class="lc-curve__tick" x="481.8" y="198" text-anchor="middle">20시</text><text class="lc-curve__tick" x="544.0" y="198" text-anchor="middle">22시</text><polyline class="lc-curve__line" points="46.0,14.0 108.2,14.0 170.5,14.0 232.8,14.0 295.0,15.6 357.2,18.9 419.5,22.1 481.8,30.2 544.0,43.2"/><g class="lc-curve__pt"><title>06시: 100%</title><circle class="lc-curve__hit" cx="46.0" cy="14.0" r="11"/><circle class="lc-curve__dot" cx="46.0" cy="14.0" r="4"/></g><g class="lc-curve__pt"><title>08시: 100%</title><circle class="lc-curve__hit" cx="108.2" cy="14.0" r="11"/><circle class="lc-curve__dot" cx="108.2" cy="14.0" r="4"/></g><g class="lc-curve__pt"><title>10시: 100%</title><circle class="lc-curve__hit" cx="170.5" cy="14.0" r="11"/><circle class="lc-curve__dot" cx="170.5" cy="14.0" r="4"/></g><g class="lc-curve__pt"><title>12시: 100%</title><circle class="lc-curve__hit" cx="232.8" cy="14.0" r="11"/><circle class="lc-curve__dot" cx="232.8" cy="14.0" r="4"/></g><g class="lc-curve__pt"><title>14시: 99%</title><circle class="lc-curve__hit" cx="295.0" cy="15.6" r="11"/><circle class="lc-curve__dot" cx="295.0" cy="15.6" r="4"/></g><g class="lc-curve__pt"><title>16시: 97%</title><circle class="lc-curve__hit" cx="357.2" cy="18.9" r="11"/><circle class="lc-curve__dot" cx="357.2" cy="18.9" r="4"/></g><g class="lc-curve__pt"><title>18시: 95%</title><circle class="lc-curve__hit" cx="419.5" cy="22.1" r="11"/><circle class="lc-curve__dot" cx="419.5" cy="22.1" r="4"/></g><g class="lc-curve__pt"><title>20시: 90%</title><circle class="lc-curve__hit" cx="481.8" cy="30.2" r="11"/><circle class="lc-curve__dot" cx="481.8" cy="30.2" r="4"/></g><g class="lc-curve__pt"><title>22시: 82%</title><circle class="lc-curve__hit" cx="544.0" cy="43.2" r="11"/><circle class="lc-curve__dot" cx="544.0" cy="43.2" r="4"/></g></svg>

??? note "시각별 값"

    | 06시 | 08시 | 10시 | 12시 | 14시 | 16시 | 18시 | 20시 | 22시 |
    |--:|--:|--:|--:|--:|--:|--:|--:|--:|
    | 100% | 100% | 100% | 100% | 99% | 97% | 95% | 90% | 82% |

## 관련 문서

- [생명체 전체 비교](index.md)
- [감지·추격](detection.md)
- [체력·공격·상태](combat.md)
