# 올드 버드 (Old Bird)

**Old Bird** · 외부 몬스터

거대한 기계. 시야 안 대상을 쫓아 밟고, 화염과 미사일을 씁니다.

## 능력치

| 항목 | 값 |
|---|---|
| 체력 (Health) | 불가 |
| 공격력 | 밟기 70/30 · 화염 · 미사일 |
| 공격 간격 | — |
| 이동속도 (m/s) | 걸음 11 · 돌진 35 |
| 파워 (Power level) · 최대 | 3 · 20 |
| 섬광탄·잽건 | 통함 |
| [레이더 점](../ship/index.md#몬스터-점-크기) (지름 m) | 2.50 |

표 읽는 법은 [생명체](index.md#표-읽는-법)에 있습니다.

## 감지·추격

- **감지 범위**: 정면 58m 앞을 중심으로 한 반경 60m 구. 정면으로는 최대 약 118m까지.
- 시야각 안이고 벽이 없어야 합니다.
- 눈에 잘 안 띄는 대상(가시성 0.58 미만)은 30m 안에서만 봅니다.
- 날고 있을 때는 시야 35° / 120m.
- 안개 (Foggy) 날씨에는 시야 거리가 최대 30m로 잘립니다.

## 경계와 공격 선택

- **경계**: 위협을 찾으면 조명을 비추며 다가갑니다. 아직 쏘지 않습니다.
    - 보이는 동안 경계 게이지가 초당 위협의 가시성(최소 0.3)만큼 찹니다. 안 보이면 줄어듭니다.
    - 게이지가 **1.4**를 넘거나, 보이는 채로 8m 안이거나, 4m 안이면 공격을 시작합니다.
- **공격 선택**: 대상이 보이고
    - **38m** 넘게 떨어져 있으면 돌진합니다(35m/s). 돌진 중 25m 안에 들어오면 조준으로 바꿉니다.
    - 그 안이면 미사일을 조준합니다. 미사일은 약 0.4초(±0.2) 간격으로 쏩니다(에셋 `fireRate`).
    - 조준하는 동안 과열 게이지가 초당 1.25 오르고, 조준하지 않으면 초당 0.92 내립니다.
    - 게이지가 1 이하일 때만 새로 조준합니다.
- **잡기**: 5.2m 안에 사람이 있으면 걸음이 끝난 뒤 잡기를 시도합니다(1.5초).
- **놓침**: 10초 동안 못 보면(마지막으로 본 곳 2m 안까지 왔으면 5초) 순찰로 돌아갑니다.

## 날기

- 순찰 경로를 다 돌았을 때 머리 위 60m가 트여 있으면 날아오릅니다.
- 날면서 12m/s로 착지 지점으로 갑니다.
- 시야 35° / 120m에 가시성 0.8 이상인 사람이 보이면 그 사람 근처로 착지 지점을 바꿉니다.

## 노리는 대상

플레이어만 노리지 않습니다. **위협**으로 잡히는 것은 다른 올드 버드만 빼고 모두 노립니다. ([위협](detection.md#위협-다른-몬스터도-보는-감지))

- 눈 없는 개, 개코 매, 숲지기, 거대 딱따구리, 납치범 여우, 가면 쓴 사람
- 바닥에 놓였거나 손에 든 희극·비극 가면 (주머니에 넣으면 안 보임)
- 가시성이 0.2 미만이면 아예 안 보입니다.

## 여러 명일 때

- 경계·공격 중에도 **다른 위협이 보이면 바로 그쪽으로** 대상을 바꿉니다. 지금 대상은 다른 위협이 안 보일 때만 유지됩니다.
- 그래서 여러 명(또는 다른 몬스터)이 시야에 있으면 대상이 자주 바뀝니다. 어느 쪽이 먼저인지는 범위 검색 순서라 정해져 있지 않습니다.
- 미사일·밟기·착지는 대상이 아니어도 범위 안 사람 모두 맞습니다.

## 공격

| 공격 | 피해 |
|---|---|
| 미사일 | 맞은 곳에서 폭발. 1m 안 즉사, 7m 안 피해 30 |
| 밟기 (걸음) | 반경 5m: 0.875m 안 70, 2.5m 안 30 |
| 착지 | 반경 10m: 1.75m 안 70, 5m 안 30 |
| 돌진 | 12m 안에 있으면 자기 자리에서 폭발. 2m 안 즉사, 5m 안 피해 30 |
| 잡아서 굽기 | 0.25초마다 피해 20, 6초 뒤 즉사 |

- 미사일 폭발은 다른 폭발과 같습니다. 몬스터에게 4.5m 안 피해 6, 6m 안 지뢰 (Landmine) 연쇄, [숲지기](forest-keeper.md)는 불이 붙습니다.
- 폭발은 크루저도 밀쳐냅니다.
- 밟기·착지에 맞으면 날아갑니다(크루저 등에 타고 있으면 안 날아감).
- **함선 바닥 위**(`isInElevator`, 함선 안과 지붕)에 있는 사람은 잡지 못합니다. 미사일·밟기는 맞습니다.
- 잡힌 사람을 **순간이동기 (Teleporter)**로 데려오면 풀려나고, 올드 버드는 고장 납니다. ([순간이동되는 순간](../ship/index.md#순간이동되는-순간))

## 함선 지붕

지붕 위 사람은 "함선 바닥 위"지만 "함선 안"은 아닙니다. ([함선 지붕](../ship/index.md#함선-지붕))

- **바깥 사다리로 지붕에 올라옵니다.** 걸을 수 있는 영역에 사다리 링크(영역 7)가 있습니다.
- 지붕 위는 함선 바닥 위(`isInElevator`)라 **잡아서 굽기를 못 합니다.**
- **미사일은 맞습니다.** 대상에서 빠지지 않습니다.
- 밟기 피해는 거리를 3차원으로 잽니다.
    - 땅에서 밟으면 지붕이 5m 넘게 높아서 걸음 밟기(2.5m 안 30)는 닿지 않고, 착지(5m 안 30)도 대부분 닿지 않습니다.
    - 올드 버드가 지붕에 올라와 있으면 그대로 맞습니다.
- 날아서 내려앉는 곳은 위로 15m가 트인 땅 위 AI 지점뿐이라 지붕에 착지하지는 않습니다.

## 잠든 올드 버드

1. 레벨을 만들 때 호스트가 하루 외부 스폰을 미리 돌려 봅니다.
2. 올드 버드가 뽑힐 때마다 **둥지**를 하나씩 놓습니다.
3. 실제 올드 버드가 스폰되면 첫 둥지 자리로 옮겨집니다. → **앞 둥지부터 깨어납니다.**
4. 장치(코어)를 뽑으면 남은 둥지마다 올드 버드가 스폰됩니다.

### 깨어나는 조건

| 조건 | 깨어나는 수 |
|---|---|
| 외부 스폰에서 올드 버드가 뽑힘 | 뽑힐 때마다 1마리 |
| 장치(코어)를 처음 뽑음 | 남은 둥지 **전부**. 뽑고 약 4.35초 뒤(방사능 경고가 뜰 때) |

- 깨어나는 시각은 둥지마다 정해져 있지 않습니다. 외부 스폰 [배치 시각](../moons/spawning.md#스폰-배치-시각)에 맞춰 깨어나고, 배치가 밀리면 같이 밀립니다.
- **소리, 접근, 시선, 타격, 폭발로는 깨어나지 않습니다.** 둥지는 몬스터가 아니라 움직이지 않는 물체이고, 여기에 반응하는 코드가 없습니다.
- 잠든 동안은 감지도 공격도 하지 않습니다. 다른 몬스터에게 위협으로도 안 잡힙니다.
- 몸에는 부딪힙니다. 18m 안에서 스캔하면 "Old Bird"로 나옵니다. 깨어난 올드 버드도 이름과 스캔 (Scan) 거리가 같아 **스캔으로는 구별할 수 없습니다.**

### 깨어날 때

1. 둥지가 사라지고 그 자리에 같은 방향으로 서서 일어나는 동작(약 1.5초)을 합니다.
2. 스폰 후 약 1초(+ 그날 나온 몬스터 한 마리당 0.005초)까지는 움직이지도 감지하지도 않습니다.
3. 그 뒤 바로 위협을 찾습니다. 첫 걸음은 다시 약 1초 뒤(스폰 후 약 2초)입니다.

### 둥지 수와 실제 스폰 수가 다를 때

- **둥지가 모자람**: 올드 버드는 둥지가 있어야만 나옵니다(`requireNestObjectsToSpawn`).
    - 둥지 없이 뽑히면 바로 사라집니다.
    - 그래서 하루에 나오는 수는 **처음 둥지 수를 넘지 못합니다.**
- **둥지가 남음**: 그날 끝까지 잠들어 있습니다. 함선이 떠날 때 치워집니다.
- **장치 (Apparatus)를 뽑은 뒤**: 둥지가 없으므로 더 나오지 않습니다.

자세한 내용은 [스폰](../moons/spawning.md#잠든-올드-버드)에 있습니다.

## 등장 확률

- **하루 동안**: 그날 한 마리 이상 나올 확률입니다. 마감 첫날(D-3) ~ 마감날(D-0) 범위이며, 마감이 가까울수록 높습니다.
- **한 번 뽑을 때**: 외부 몬스터를 한 마리 뽑을 때 이 몬스터가 나올 확률입니다. (희귀도 × [시간 곡선](#시간대)) 시각에 따라 달라지면 범위로 적었습니다.
- 몬스터를 죽이지 않았다고 보고 계산했습니다. 계산 방법은 [시간대별 기대 스폰](../moons/forecast.md#계산-방법)에 있습니다.
- 표에 없는 위성에는 나오지 않습니다.

| 위성 | 하루 동안 | 하루 동안 (일식) | 한 번 뽑을 때 | 희귀도 |
|---|--:|--:|--:|--:|
| [엠브리온](../moons/embrion.md) | 100% | 100% | 67 ~ 88% | 100 |
| [아터피스](../moons/artifice.md) | 91 ~ 92% | 72% | 20 ~ 48% | 45 |
| [타이탄](../moons/titan.md) | 11 ~ 12% | 2% | 1 ~ 6% | 7 |
| [애더먼스](../moons/adamance.md) | 12 ~ 14% | 4 ~ 5% | 0 ~ 3% | 3 |
| [오펜스](../moons/offense.md) | 7% | 2% | 0 ~ 2% | 5 |
| [다인](../moons/dine.md) | 5 ~ 6% | 1% 미만 | 0 ~ 2% | 3 |
| [익스페리멘테이션](../moons/experimentation.md) | 4% | 1 ~ 2% | 0 ~ 2% | 3 |
| [보우](../moons/vow.md) | 1% 미만 | 1% 미만 | 1% 미만 | 1 |

### 시각별로 이미 나왔을 확률

그 시각의 스폰 배치까지 한 마리 이상 나왔을 확률입니다. 색이 진할수록 높습니다. (일식 아님, 마감 첫날(D-3) 기준)

| 위성 | 08시 | 10시 | 12시 | 14시 | 16시 | 18시 | 20시 | 22시 |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| [엠브리온](../moons/embrion.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.60">36%</span> | <span class="lc-heat" style="--p:0.99">98%</span> | <span class="lc-heat" style="--p:1.00">100%</span> | <span class="lc-heat" style="--p:1.00">100%</span> | <span class="lc-heat" style="--p:1.00">100%</span> |
| [아터피스](../moons/artifice.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.24">6%</span> | <span class="lc-heat" style="--p:0.61">37%</span> | <span class="lc-heat" style="--p:0.85">73%</span> | <span class="lc-heat" style="--p:0.95">89%</span> | <span class="lc-heat" style="--p:0.96">92%</span> | <span class="lc-heat" style="--p:0.96">92%</span> |
| [타이탄](../moons/titan.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.08">1%</span> | <span class="lc-heat" style="--p:0.18">3%</span> | <span class="lc-heat" style="--p:0.26">7%</span> | <span class="lc-heat" style="--p:0.32">10%</span> | <span class="lc-heat" style="--p:0.34">12%</span> |
| [애더먼스](../moons/adamance.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.06">1% 미만</span> | <span class="lc-heat" style="--p:0.13">2%</span> | <span class="lc-heat" style="--p:0.23">5%</span> | <span class="lc-heat" style="--p:0.34">12%</span> |
| [오펜스](../moons/offense.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.04">1% 미만</span> | <span class="lc-heat" style="--p:0.10">1%</span> | <span class="lc-heat" style="--p:0.14">2%</span> | <span class="lc-heat" style="--p:0.21">5%</span> | <span class="lc-heat" style="--p:0.26">7%</span> |
| [다인](../moons/dine.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.06">1% 미만</span> | <span class="lc-heat" style="--p:0.11">1%</span> | <span class="lc-heat" style="--p:0.21">4%</span> | <span class="lc-heat" style="--p:0.25">6%</span> |
| [익스페리멘테이션](../moons/experimentation.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.05">1% 미만</span> | <span class="lc-heat" style="--p:0.12">2%</span> | <span class="lc-heat" style="--p:0.20">4%</span> |
| [보우](../moons/vow.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.03">1% 미만</span> | <span class="lc-heat" style="--p:0.04">1% 미만</span> |

시각은 스폰 배치의 곡선 시각이라 실제로 나오는 시각과 조금 다릅니다. ([그래프 읽는 법](../moons/forecast.md#그래프-읽는-법))

## 시간대

그 시각에 희귀도가 몇 %로 적용되는지입니다. (100% = 그대로, 0% = 안 나옴) 자세한 설명은 [생명체](index.md#시간대)에 있습니다.

가장 높을 때 **115%**(22시)로 평소보다 더 잘 뽑힙니다. 이른 시간에는 **24%**로 낮고, 늦을수록 올라갑니다.

<svg class="lc-curve" viewBox="0 0 560 210" role="img" aria-label="시간 곡선: 6시 24%, 8시 28%, 10시 37%, 12시 50%, 14시 64%, 16시 79%, 18시 94%, 20시 106%, 22시 115%"><line class="lc-curve__grid" x1="46" x2="544" y1="176.0" y2="176.0"/><text class="lc-curve__tick" x="40" y="180.0" text-anchor="end">0%</text><line class="lc-curve__grid" x1="46" x2="544" y1="108.5" y2="108.5"/><text class="lc-curve__tick" x="40" y="112.5" text-anchor="end">50%</text><line class="lc-curve__base" x1="46" x2="544" y1="41.0" y2="41.0"/><text class="lc-curve__tick" x="40" y="45.0" text-anchor="end">100%</text><text class="lc-curve__tick" x="46.0" y="198" text-anchor="middle">06시</text><text class="lc-curve__tick" x="108.2" y="198" text-anchor="middle">08시</text><text class="lc-curve__tick" x="170.5" y="198" text-anchor="middle">10시</text><text class="lc-curve__tick" x="232.8" y="198" text-anchor="middle">12시</text><text class="lc-curve__tick" x="295.0" y="198" text-anchor="middle">14시</text><text class="lc-curve__tick" x="357.2" y="198" text-anchor="middle">16시</text><text class="lc-curve__tick" x="419.5" y="198" text-anchor="middle">18시</text><text class="lc-curve__tick" x="481.8" y="198" text-anchor="middle">20시</text><text class="lc-curve__tick" x="544.0" y="198" text-anchor="middle">22시</text><polyline class="lc-curve__line" points="46.0,143.6 108.2,138.2 170.5,126.0 232.8,108.5 295.0,89.6 357.2,69.3 419.5,49.1 481.8,32.9 544.0,20.8"/><g class="lc-curve__pt"><title>06시: 24%</title><circle class="lc-curve__hit" cx="46.0" cy="143.6" r="11"/><circle class="lc-curve__dot" cx="46.0" cy="143.6" r="4"/></g><g class="lc-curve__pt"><title>08시: 28%</title><circle class="lc-curve__hit" cx="108.2" cy="138.2" r="11"/><circle class="lc-curve__dot" cx="108.2" cy="138.2" r="4"/></g><g class="lc-curve__pt"><title>10시: 37%</title><circle class="lc-curve__hit" cx="170.5" cy="126.0" r="11"/><circle class="lc-curve__dot" cx="170.5" cy="126.0" r="4"/></g><g class="lc-curve__pt"><title>12시: 50%</title><circle class="lc-curve__hit" cx="232.8" cy="108.5" r="11"/><circle class="lc-curve__dot" cx="232.8" cy="108.5" r="4"/></g><g class="lc-curve__pt"><title>14시: 64%</title><circle class="lc-curve__hit" cx="295.0" cy="89.6" r="11"/><circle class="lc-curve__dot" cx="295.0" cy="89.6" r="4"/></g><g class="lc-curve__pt"><title>16시: 79%</title><circle class="lc-curve__hit" cx="357.2" cy="69.3" r="11"/><circle class="lc-curve__dot" cx="357.2" cy="69.3" r="4"/></g><g class="lc-curve__pt"><title>18시: 94%</title><circle class="lc-curve__hit" cx="419.5" cy="49.1" r="11"/><circle class="lc-curve__dot" cx="419.5" cy="49.1" r="4"/></g><g class="lc-curve__pt"><title>20시: 106%</title><circle class="lc-curve__hit" cx="481.8" cy="32.9" r="11"/><circle class="lc-curve__dot" cx="481.8" cy="32.9" r="4"/></g><g class="lc-curve__pt"><title>22시: 115%</title><circle class="lc-curve__hit" cx="544.0" cy="20.8" r="11"/><circle class="lc-curve__dot" cx="544.0" cy="20.8" r="4"/></g></svg>

??? note "시각별 값"

    | 06시 | 08시 | 10시 | 12시 | 14시 | 16시 | 18시 | 20시 | 22시 |
    |--:|--:|--:|--:|--:|--:|--:|--:|--:|
    | 24% | 28% | 37% | 50% | 64% | 79% | 94% | 106% | 115% |

## 관련 문서

- [생명체 전체 비교](index.md)
- [감지·추격](detection.md)
- [체력·공격·상태](combat.md)
