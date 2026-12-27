# 회로 벌 (Circuit Bees)

**Circuit Bees** · 주간 몬스터

벌집 (Hive) 주변을 지킵니다. 벌집을 들면 그 사람을 끝까지 쫓습니다.

## 능력치

| 항목 | 값 |
|---|---|
| 체력 (Health) | 불가 |
| 공격력 | 10 · 체력 낮으면 즉사 |
| 공격 간격 | 0.4초 |
| 이동속도 (m/s) | 4 · 6 · 분노 10.3 |
| 파워 (Power level) · 최대 | 1 · 6 |
| 섬광탄·잽건 | **안 통함** |
| [레이더 점](../ship/index.md#몬스터-점-크기) (지름 m) | 없음 |
| 상태 번호 | 1 이상 = 공격 |

표 읽는 법은 [생명체](index.md#표-읽는-법)에 있습니다.

## 감지·추격

- **시야**: 모든 방향 16m
- 벌집에서 **10m** 안(`defenseDistance`, 프리팹 값)에 있는 플레이어가 보이면 공격합니다.
    - 대상이 벌집에서 15m(10m + 5m) 넘게 멀어지면 쫓기를 그만둡니다.
- **벌집을 들면** 무조건 그 사람을 쫓습니다.
- 시야가 4.5초 끊기면 포기합니다.
- 피해 10, 0.4초마다. 체력 10 이하이거나 중상이면 즉사입니다.
    - 죽이면 4초 동안 시체 (Body) 위에 머뭅니다.
- 쫓던 사람이 순간이동하면 대상을 잊습니다.
- **판정**: 벌떼를 감싸는 반지름 2.48m 캡슐입니다. ([판정 크기](combat.md#몬스터별-판정-크기))
    - 쫓고 있지 않던 벌도 닿으면 감전시키고 공격 상태로 바뀝니다.
- **벽·함선을 뚫고 공격합니다.** 닿기 판정에 벽 검사도 함선 검사도 없습니다.
    - 판정이 벽이나 함선 벽 너머로 나와 겹치면 문이 닫혀 있어도 감전됩니다.
- **물속**에 잠긴 플레이어는 노리지 않습니다. 쫓기던 중 물에 들어가도 쫓기를 그만둡니다.

### 벌집을 옮기면

- 벌은 벌집이 원래 자리에서 6m 넘게 옮겨졌는지 벌집 근처(4m 안, 또는 벽 없이 8m 안)에서 확인합니다.
- 벌집이 사라졌으면 **쫓던 곳 근처부터 벌집을 찾아다닙니다.**
    - 찾는 동안 들고 있는 사람을 보면 그 사람을 쫓습니다.
- 벌집을 9m 안 보이는 곳에 내려놓으면 그 자리를 새 둥지로 압니다.
- [개코 매](baboon-hawk.md#둥지와-폐기물)는 벌집을 줍지 않습니다.
- [비축 벌레](hoarding-bug.md#주워-가는-물건)는 벌집이 시설 안에 있으면 주워 갈 수 있습니다.

## 떠날 때

- 주간 몬스터라 정해진 시각이 지나면 흩어지며 6초 뒤 사라집니다. 벌집(폐기물)은 남습니다.

## 함선 지붕

지붕 위 사람은 "함선 바닥 위"지만 "함선 안"은 아닙니다. ([함선 지붕](../ship/index.md#함선-지붕))

- **바깥 사다리로 지붕에 올라옵니다.** 걸을 수 있는 영역에 사다리 링크(영역 7)가 있습니다.
- 땅에 있을 때 벌 떼 판정은 약 4.2m까지라 지붕에 닿지 않습니다. 쫓는 중이면 사다리로 올라옵니다.

## 벌집

| 벌집 위치 | 가치 |
|---|---|
| 함선에서 40m 안 | 40~99 |
| 그 밖 | 50~149 |

### 같은 날 벌집은 가치가 같음

벌집이 여러 개인 날, 함선에서 40m 넘게 떨어진 벌집은 **전부 가치가 같습니다.**

- 하나를 스캔해서 비싸면 나머지도 비싸고, 싸면 나머지도 쌉니다. 하나만 보고 더 찾으러 갈지 정하면 됩니다.
- 40m 안에 있는 벌집만 같은 날 다른 벌집보다 10~50 쌉니다.
- 벌집은 하루에 한 번, 함선이 내려앉기 전에 한꺼번에 생깁니다. 나중에 더 생기지 않습니다.

| 위성 | 벌집이 있는 날 | 2개 이상인 날 |
|---|--:|--:|
| [어슈어런스](../moons/assurance.md) | 81% | 48% |
| [마치](../moons/march.md) | 65% | 46% |
| [보우](../moons/vow.md) | 42% | 18% |
| [애더먼스](../moons/adamance.md) | 39% | 14% |
| [익스페리멘테이션](../moons/experimentation.md) | 22% | 5% |
| [아터피스](../moons/artifice.md) | 21% | 4% |

- 보우와 아터피스는 [광산인 날에 벌집이 거의 없습니다](../moons/index.md#보우와-아터피스의-광산에는-벌집이-거의-없음).

??? note "왜 같은가"
    가치는 `시드 + 1314 + 지금까지 나온 벌 떼 수`로 만든 난수에서 정합니다(`SpawnHiveNearEnemy`).
    그런데 벌 떼는 한 배치에서 모두 만들어진 뒤에 이 계산을 하므로, "지금까지 나온 수"가 모두 같은 값이 됩니다.

    코드로 확인했습니다. 실제 게임 로그에서 벌집이 2개 나온 날의 벌집 하나가 계산대로 88이었습니다. 두 벌집의 가치를 나란히 비교해 보지는 않았습니다.

## 여러 명일 때

- 처음 노리는 사람은 벌집 10m 안에서 보이는 사람 중 **번호가 앞선 사람**입니다. 가까운 순이 아닙니다. ([번호 순 판정](detection.md#여러-명일-때))
- 쫓는 동안 **대상은 바뀌지 않습니다.** 대상이 벌집에서 15m 넘게 멀어지거나 죽어야 그만두고 다시 고릅니다.
- 피해는 대상이 아니어도 벌 떼에 닿은 사람 누구나 받습니다.
- 벌집이 없어졌을 때는 보이는 사람 중 **이 벌집을 든 사람**을 가장 먼저 쫓습니다.

## 등장 확률

- **하루 동안**: 그날 한 마리 이상 나올 확률입니다. 주간 몬스터는 날씨·마감과 관계없습니다.
- **한 번 뽑을 때**: 주간 몬스터를 한 마리 뽑을 때 이 몬스터가 나올 확률입니다. (희귀도 × [시간 곡선](#시간대)) 시각에 따라 달라지면 범위로 적었습니다.
- 몬스터를 죽이지 않았다고 보고 계산했습니다. 계산 방법은 [시간대별 기대 스폰](../moons/forecast.md#계산-방법)에 있습니다.
- 표에 없는 위성에는 나오지 않습니다.

| 위성 | 하루 동안 | 한 번 뽑을 때 | 희귀도 |
|---|--:|--:|--:|
| [어슈어런스](../moons/assurance.md) | 81% | 0 ~ 23% | 43 |
| [마치](../moons/march.md) | 65% | 0 ~ 38% | 70 |
| [보우](../moons/vow.md) | 43% | 0 ~ 20% | 36 |
| [애더먼스](../moons/adamance.md) | 40% | 0 ~ 11% | 12 |
| [익스페리멘테이션](../moons/experimentation.md) | 22% | 0 ~ 16% | 22 |
| [아터피스](../moons/artifice.md) | 20% | 0 ~ 17% | 30 |

### 시각별로 이미 나왔을 확률

그 시각의 스폰 배치까지 한 마리 이상 나왔을 확률입니다. 색이 진할수록 높습니다. (주간 몬스터는 날씨·마감과 관계없습니다)

| 위성 | 08시 | 10시 | 12시 | 14시 | 16시 | 18시 | 20시 | 22시 |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| [어슈어런스](../moons/assurance.md) | <span class="lc-heat" style="--p:0.90">81%</span> | <span class="lc-heat" style="--p:0.90">81%</span> | <span class="lc-heat" style="--p:0.90">81%</span> | <span class="lc-heat" style="--p:0.90">81%</span> | <span class="lc-heat" style="--p:0.90">81%</span> | <span class="lc-heat" style="--p:0.90">81%</span> | <span class="lc-heat" style="--p:0.90">81%</span> | <span class="lc-heat" style="--p:0.90">81%</span> |
| [마치](../moons/march.md) | <span class="lc-heat" style="--p:0.80">65%</span> | <span class="lc-heat" style="--p:0.80">65%</span> | <span class="lc-heat" style="--p:0.80">65%</span> | <span class="lc-heat" style="--p:0.80">65%</span> | <span class="lc-heat" style="--p:0.80">65%</span> | <span class="lc-heat" style="--p:0.80">65%</span> | <span class="lc-heat" style="--p:0.80">65%</span> | <span class="lc-heat" style="--p:0.80">65%</span> |
| [보우](../moons/vow.md) | <span class="lc-heat" style="--p:0.66">43%</span> | <span class="lc-heat" style="--p:0.66">43%</span> | <span class="lc-heat" style="--p:0.66">43%</span> | <span class="lc-heat" style="--p:0.66">43%</span> | <span class="lc-heat" style="--p:0.66">43%</span> | <span class="lc-heat" style="--p:0.66">43%</span> | <span class="lc-heat" style="--p:0.66">43%</span> | <span class="lc-heat" style="--p:0.66">43%</span> |
| [애더먼스](../moons/adamance.md) | <span class="lc-heat" style="--p:0.63">40%</span> | <span class="lc-heat" style="--p:0.63">40%</span> | <span class="lc-heat" style="--p:0.63">40%</span> | <span class="lc-heat" style="--p:0.63">40%</span> | <span class="lc-heat" style="--p:0.63">40%</span> | <span class="lc-heat" style="--p:0.63">40%</span> | <span class="lc-heat" style="--p:0.63">40%</span> | <span class="lc-heat" style="--p:0.63">40%</span> |
| [익스페리멘테이션](../moons/experimentation.md) | <span class="lc-heat" style="--p:0.47">22%</span> | <span class="lc-heat" style="--p:0.47">22%</span> | <span class="lc-heat" style="--p:0.47">22%</span> | <span class="lc-heat" style="--p:0.47">22%</span> | <span class="lc-heat" style="--p:0.47">22%</span> | <span class="lc-heat" style="--p:0.47">22%</span> | <span class="lc-heat" style="--p:0.47">22%</span> | <span class="lc-heat" style="--p:0.47">22%</span> |
| [아터피스](../moons/artifice.md) | <span class="lc-heat" style="--p:0.45">20%</span> | <span class="lc-heat" style="--p:0.45">20%</span> | <span class="lc-heat" style="--p:0.45">20%</span> | <span class="lc-heat" style="--p:0.45">20%</span> | <span class="lc-heat" style="--p:0.45">20%</span> | <span class="lc-heat" style="--p:0.45">20%</span> | <span class="lc-heat" style="--p:0.45">20%</span> | <span class="lc-heat" style="--p:0.45">20%</span> |

시각은 스폰 배치의 곡선 시각이라 실제로 나오는 시각과 조금 다릅니다. ([그래프 읽는 법](../moons/forecast.md#그래프-읽는-법))

## 시간대

그 시각에 희귀도가 몇 %로 적용되는지입니다. (100% = 그대로, 0% = 안 나옴) 자세한 설명은 [생명체](index.md#시간대)에 있습니다.

10시부터는 **0%**라 새로 뽑히지 않습니다.

<svg class="lc-curve" viewBox="0 0 560 210" role="img" aria-label="시간 곡선: 6시 100%, 8시 96%, 10시 0%, 12시 0%, 14시 0%, 16시 0%, 18시 0%, 20시 0%, 22시 0%"><line class="lc-curve__grid" x1="46" x2="544" y1="176.0" y2="176.0"/><text class="lc-curve__tick" x="40" y="180.0" text-anchor="end">0%</text><line class="lc-curve__grid" x1="46" x2="544" y1="95.0" y2="95.0"/><text class="lc-curve__tick" x="40" y="99.0" text-anchor="end">50%</text><line class="lc-curve__base" x1="46" x2="544" y1="14.0" y2="14.0"/><text class="lc-curve__tick" x="40" y="18.0" text-anchor="end">100%</text><text class="lc-curve__tick" x="46.0" y="198" text-anchor="middle">06시</text><text class="lc-curve__tick" x="108.2" y="198" text-anchor="middle">08시</text><text class="lc-curve__tick" x="170.5" y="198" text-anchor="middle">10시</text><text class="lc-curve__tick" x="232.8" y="198" text-anchor="middle">12시</text><text class="lc-curve__tick" x="295.0" y="198" text-anchor="middle">14시</text><text class="lc-curve__tick" x="357.2" y="198" text-anchor="middle">16시</text><text class="lc-curve__tick" x="419.5" y="198" text-anchor="middle">18시</text><text class="lc-curve__tick" x="481.8" y="198" text-anchor="middle">20시</text><text class="lc-curve__tick" x="544.0" y="198" text-anchor="middle">22시</text><polyline class="lc-curve__line" points="46.0,14.0 108.2,20.5 170.5,176.0 232.8,176.0 295.0,176.0 357.2,176.0 419.5,176.0 481.8,176.0 544.0,176.0"/><g class="lc-curve__pt"><title>06시: 100%</title><circle class="lc-curve__hit" cx="46.0" cy="14.0" r="11"/><circle class="lc-curve__dot" cx="46.0" cy="14.0" r="4"/></g><g class="lc-curve__pt"><title>08시: 96%</title><circle class="lc-curve__hit" cx="108.2" cy="20.5" r="11"/><circle class="lc-curve__dot" cx="108.2" cy="20.5" r="4"/></g><g class="lc-curve__pt"><title>10시: 0%</title><circle class="lc-curve__hit" cx="170.5" cy="176.0" r="11"/><circle class="lc-curve__dot" cx="170.5" cy="176.0" r="4"/></g><g class="lc-curve__pt"><title>12시: 0%</title><circle class="lc-curve__hit" cx="232.8" cy="176.0" r="11"/><circle class="lc-curve__dot" cx="232.8" cy="176.0" r="4"/></g><g class="lc-curve__pt"><title>14시: 0%</title><circle class="lc-curve__hit" cx="295.0" cy="176.0" r="11"/><circle class="lc-curve__dot" cx="295.0" cy="176.0" r="4"/></g><g class="lc-curve__pt"><title>16시: 0%</title><circle class="lc-curve__hit" cx="357.2" cy="176.0" r="11"/><circle class="lc-curve__dot" cx="357.2" cy="176.0" r="4"/></g><g class="lc-curve__pt"><title>18시: 0%</title><circle class="lc-curve__hit" cx="419.5" cy="176.0" r="11"/><circle class="lc-curve__dot" cx="419.5" cy="176.0" r="4"/></g><g class="lc-curve__pt"><title>20시: 0%</title><circle class="lc-curve__hit" cx="481.8" cy="176.0" r="11"/><circle class="lc-curve__dot" cx="481.8" cy="176.0" r="4"/></g><g class="lc-curve__pt"><title>22시: 0%</title><circle class="lc-curve__hit" cx="544.0" cy="176.0" r="11"/><circle class="lc-curve__dot" cx="544.0" cy="176.0" r="4"/></g></svg>

??? note "시각별 값"

    | 06시 | 08시 | 10시 | 12시 | 14시 | 16시 | 18시 | 20시 | 22시 | 떠남 |
    |--:|--:|--:|--:|--:|--:|--:|--:|--:|---|
    | 100% | 96% | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 23:57 |

주간 몬스터는 "떠남" 시각이 지나면 떠나고, 그 뒤로는 스폰되지도 않습니다.

## 관련 문서

- [생명체 전체 비교](index.md)
- [감지·추격](detection.md)
- [체력·공격·상태](combat.md)
- [폐기물: 벌집](../scrap/index.md#몬스터특수-폐기물)
