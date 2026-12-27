# 가면 쓴 사람 (Masked)

**Masked** · 실내 몬스터

플레이어를 흉내 내며 돌아다니다, 붙잡으면 즉사시킵니다.

## 능력치

| 항목 | 값 |
|---|---|
| 체력 (Health) | 4 |
| 공격력 | 즉사 |
| 공격 간격 | — |
| 이동속도 (m/s) | 걷기 3.8 · 달리기 7~8 |
| 파워 (Power level) · 최대 | 1 · 10 |
| 섬광탄·잽건 | 통함 |
| [레이더 점](../ship/index.md#몬스터-점-크기) (지름 m) | 1.65 · 빨간 점이 아니라 플레이어와 같은 점 (방향 표시 포함) |
| 상태 번호 | 1 추격 |

표 읽는 법은 [생명체](index.md#표-읽는-법)에 있습니다.

## 감지·추격

- **감지** (둘 중 하나)
    - 시야 45° / 60m
    - 플레이어가 20m 안에서 정면(4° 이내)으로 쳐다봄
- **추격 중**: 시야 70° / 50m (3m 무관)
- **끝**: 3.5초 동안 놓치면 주변을 뒤지고, 10초면 포기합니다.
- **추격 중 거리**: 17m 넘으면 달리고, 12m 안이면 걷고, 6m 안이면 팔을 내밉니다.
- **무작위로 달리기**: 0.7~5초마다 판정합니다.
    - 기력(최대 6초)이 5 이상이면 실내 20%·실외 35%(추격 중은 1/3) 확률로 달리기 시작합니다.
    - 달리는 중에는 실내 70%·실외 20% 확률로 멈춥니다. 멈추면 6초 쉽니다.
    - 달리지 않을 때는 무작위 방향을 쳐다봅니다.

## 슈트와 가면으로 구분하기

| 어떻게 생겼나 | 슈트 | 가면 |
|---|---|---|
| 벤트 (Vent)에서 나옴 | 항상 **주황색 슈트 (Orange suit)** | 희극 |
| 붙잡혀 죽은 플레이어 | 그 사람이 입던 슈트 | 희극 |
| [가면 폐기물](#가면-폐기물)에 죽은 플레이어 | 그 사람이 입던 슈트 | 그 사람이 쓴 가면 |

- 벤트에서 나온 것은 프리팹의 기본 모습을 그대로 씁니다. 슈트를 무작위로 고르는 코드가 없습니다.
- **모두 주황색이 아닌 슈트를 입으면**, 주황색 슈트를 입은 사람은 전부 가면 쓴 사람입니다.
    - 슈트는 [교체 진열](../ship/index.md#슈트-교체-진열)에서 삽니다. 가장 싼 것은 60 크레딧입니다.
- 슈트가 같으면 비극 가면을 쓴 것은 반드시 동료였던 사람입니다.
- 코드와 에셋으로 확인했고, 게임 안에서는 확인하지 않았습니다.

### 웃음소리로 구분하기

가면 쓴 사람은 돌아다니는 동안 저절로 소리를 냅니다(`RandomPeriodicAudioPlayer`).

| 가면 | 소리 | 얼마나 자주 |
|---|---|---|
| 희극 | **웃음소리** | 6~16초마다 40%. 평균 **28초에 한 번** |
| 비극 | 우는 소리 | 위와 같음. 다만 처음에는 안 날 수 있음 |

- 25m 안에서 들립니다. 벤트에서 나온 것은 전부 희극 가면이라 웃습니다.
- 진짜 동료의 몸에서는 이런 소리가 나지 않습니다. 멀리 보이는 사람이 누구인지 모르겠으면 다가가기 전에 30초쯤 들어 보세요.
    - 동료가 [가면 폐기물](#가면-폐기물)을 들고 있을 때도 같은 소리가 나지만 훨씬 드뭅니다. 5~130초마다 20%, 평균 5분 반에 한 번입니다.
- 바닥에 놓인 가면 폐기물도 같은 소리를 냅니다. 23m 안에서 들려서, 웃음소리를 따라가면 가면을 찾을 수 있습니다.
- [소리를 듣는 몬스터](noise.md#다른-몬스터-소리)도 이 소리를 듣습니다(7m, 크기 0.6).
- 비극 가면은 몬스터가 생긴 다음에 켜집니다. 네트워크 라이브러리가 꺼져 있던 부품을 건너뛰어서, 쫓는 대상이 바뀐 뒤에야 소리가 납니다.
- 코드와 에셋으로 확인했고, 게임 안에서는 확인하지 않았습니다.

## 가면 폐기물

- 희극·비극 가면 (Comedy · Tragedy)을 **손에 들고 사용 버튼을 누르고 있으면** 얼굴에 대고 있게 됩니다.
    - 손에 든 지 10초가 지나면, 대고 있는 동안 5초마다 65% 확률로 달라붙기 시작합니다.
    - 달라붙기 시작하면 버튼을 떼거나 버려도 멈출 수 없습니다. 5초 뒤(한 번 취소된 적이 있으면 8초 뒤) 질식사하고 가면 쓴 사람이 됩니다.
- 뒤집어쓰는 순간 소리(8m / 크기 0.6)가 납니다. 눈 없는 개가 8m 안 어디서든 바로 분노합니다.

## 붙잡기

- 닿으면 붙잡고, 약 **3초** 뒤 죽입니다. 시체 (Body)는 남지 않습니다.
- 죽기 전에 **순간이동기 (Teleporter)**로 데려오면 풀려납니다. ([순간이동되는 순간](../ship/index.md#순간이동되는-순간))
- 죽은 플레이어는 같은 옷을 입은 **새 가면 쓴 사람**이 됩니다. 죽은 곳이 건물 안이면 안에, 밖이면 밖에 생깁니다.
- 기절 (Stun) 중이거나 출입구를 쓴 지 1.75초 안에는 붙잡지 않습니다.
- 맞으면 **0.38초** 동안 비틀거립니다(기절과 같은 처리. 타이머 0.5 × 배율 0.75).
    - 섬광탄으로 기절해 있을 때 때리면 남은 기절 시간도 이 값으로 **줄어듭니다**.

## 돌아다니기

- **정문 (Main entrance)**을 써서 건물 안팎을 오갑니다. 광산 (Mineshaft) 던전에서는 엘리베이터도 탑니다.
- 건물 안에 살아 있는 플레이어가 없으면 정문으로 나갑니다.
- 사람이 정문을 열 때는 반대편에서도 삐걱거리지만, 가면 쓴 사람은 여닫는 소리만 납니다. ([문소리로 알 수 있는 것](../environment/facility.md#문소리로-알-수-있는-것))

### 함선

- 바깥에서 함선 22m 안을 17초 넘게 돌아다니면 **함선 안으로 들어갑니다**.
- 함선 안에서는 숨는 자리(함선 안 지점 중 무작위)에 가서 웅크리고 있습니다.
    - 플레이어가 20m 안에서 보이면 쫓습니다. 4m 안에서 눈이 마주쳐도 쫓습니다.
    - 6m 안 사람은 쳐다만 봅니다.
- 함선에서 27m 넘게 멀어지거나 관심이 식으면 다시 돌아다닙니다.

### 순간이동기

- 가면에 죽어 가면 쓴 사람이 된 플레이어를 **함선 모니터에서 골라 순간이동기를 쓰면**, 그 가면 쓴 사람이 함선 순간이동기 위로 옵니다.
- 시체 대신 몬스터가 오므로 조심해야 합니다. [시체꽃](cadaver-bloom.md)이 된 플레이어도 같습니다.

## 함선 지붕

지붕 위 사람은 "함선 바닥 위"지만 "함선 안"은 아닙니다. ([함선 지붕](../ship/index.md#함선-지붕))

- **바깥 사다리로 지붕에 올라옵니다.** 걸을 수 있는 영역에 사다리 링크(영역 7)가 있습니다.
- 지붕 위 사람을 쫓아 올라와 붙잡습니다.
- 지붕에서 가면을 쓴 채 죽으면 가면 쓴 사람이 죽은 자리에서 10m 안 가장 가까운 내비메시에 생깁니다. 그래서 대개 지붕 위에 생깁니다.

## 여러 명일 때

- 보이는 사람 중 **가장 가까운 사람**을 쫓습니다. 추격 중에는 다른 사람이 3m 넘게 더 가까워야 바뀝니다.
- 자기가 있는 쪽(시설 안 또는 밖)에 노릴 사람이 **아무도 없으면 입구로 가서 반대편으로 넘어갑니다.** 사람이 있는 쪽으로 따라오는 셈입니다.
    - 입구를 쓴 뒤 3초는 다시 쓰지 않습니다.
    - 광산(엘리베이터 시설)에서는 엘리베이터를 타고 사람이 있는 층으로 갑니다.

## 등장 확률

- **하루 동안**: 그날 한 마리 이상 나올 확률입니다. 마감 첫날(D-3) ~ 마감날(D-0) 범위이며, 마감이 가까울수록 높습니다.
- **한 번 뽑을 때**: 실내 몬스터를 한 마리 뽑을 때 이 몬스터가 나올 확률입니다. (희귀도 × [시간 곡선](#시간대)) 시각에 따라 달라지면 범위로 적었습니다.
- 몬스터를 죽이지 않았다고 보고 계산했습니다. 계산 방법은 [시간대별 기대 스폰](../moons/forecast.md#계산-방법)에 있습니다.
- 표에 없는 위성에는 나오지 않습니다.

| 위성 | 하루 동안 | 하루 동안 (일식) | 한 번 뽑을 때 | 희귀도 |
|---|--:|--:|--:|--:|
| [타이탄](../moons/titan.md) | 55% | 55 ~ 57% | 5 ~ 6% | 32 |
| [아터피스](../moons/artifice.md) | 47 ~ 52% | 52% | 7% | 89 |
| [렌드](../moons/rend.md) | 39% | 40% | 6% | 25 |
| [애더먼스](../moons/adamance.md) | 3% | 3 ~ 4% | 1% 미만 | 2 |

### 시각별로 이미 나왔을 확률

그 시각의 스폰 배치까지 한 마리 이상 나왔을 확률입니다. 색이 진할수록 높습니다. (일식 아님, 마감 첫날(D-3) 기준)

| 위성 | 06시 | 08시 | 10시 | 12시 | 14시 | 16시 | 18시 | 20시 | 22시 |
|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| [타이탄](../moons/titan.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.18">3%</span> | <span class="lc-heat" style="--p:0.35">13%</span> | <span class="lc-heat" style="--p:0.51">26%</span> | <span class="lc-heat" style="--p:0.66">43%</span> | <span class="lc-heat" style="--p:0.73">54%</span> | <span class="lc-heat" style="--p:0.74">55%</span> | <span class="lc-heat" style="--p:0.74">55%</span> | <span class="lc-heat" style="--p:0.74">55%</span> |
| [아터피스](../moons/artifice.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.09">1%</span> | <span class="lc-heat" style="--p:0.19">4%</span> | <span class="lc-heat" style="--p:0.29">9%</span> | <span class="lc-heat" style="--p:0.42">18%</span> | <span class="lc-heat" style="--p:0.55">30%</span> | <span class="lc-heat" style="--p:0.63">40%</span> | <span class="lc-heat" style="--p:0.68">47%</span> |
| [렌드](../moons/rend.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.07">0%</span> | <span class="lc-heat" style="--p:0.18">3%</span> | <span class="lc-heat" style="--p:0.29">9%</span> | <span class="lc-heat" style="--p:0.41">17%</span> | <span class="lc-heat" style="--p:0.51">26%</span> | <span class="lc-heat" style="--p:0.58">34%</span> | <span class="lc-heat" style="--p:0.61">38%</span> | <span class="lc-heat" style="--p:0.62">39%</span> |
| [애더먼스](../moons/adamance.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.03">1% 미만</span> | <span class="lc-heat" style="--p:0.03">1% 미만</span> | <span class="lc-heat" style="--p:0.08">1%</span> | <span class="lc-heat" style="--p:0.18">3%</span> | <span class="lc-heat" style="--p:0.18">3%</span> |

시각은 스폰 배치의 곡선 시각이라 실제로 나오는 시각과 조금 다릅니다. ([그래프 읽는 법](../moons/forecast.md#그래프-읽는-법))

## 시간대

그 시각에 희귀도가 몇 %로 적용되는지입니다. (100% = 그대로, 0% = 안 나옴) 자세한 설명은 [생명체](index.md#시간대)에 있습니다.

하루 내내 거의 그대로입니다. 가장 낮을 때도 **96%**(06시)입니다.

<svg class="lc-curve" viewBox="0 0 560 210" role="img" aria-label="시간 곡선: 6시 96%, 8시 97%, 10시 98%, 12시 99%, 14시 99%, 16시 99%, 18시 99%, 20시 99%, 22시 99%"><line class="lc-curve__grid" x1="46" x2="544" y1="176.0" y2="176.0"/><text class="lc-curve__tick" x="40" y="180.0" text-anchor="end">0%</text><line class="lc-curve__grid" x1="46" x2="544" y1="95.0" y2="95.0"/><text class="lc-curve__tick" x="40" y="99.0" text-anchor="end">50%</text><line class="lc-curve__base" x1="46" x2="544" y1="14.0" y2="14.0"/><text class="lc-curve__tick" x="40" y="18.0" text-anchor="end">100%</text><text class="lc-curve__tick" x="46.0" y="198" text-anchor="middle">06시</text><text class="lc-curve__tick" x="108.2" y="198" text-anchor="middle">08시</text><text class="lc-curve__tick" x="170.5" y="198" text-anchor="middle">10시</text><text class="lc-curve__tick" x="232.8" y="198" text-anchor="middle">12시</text><text class="lc-curve__tick" x="295.0" y="198" text-anchor="middle">14시</text><text class="lc-curve__tick" x="357.2" y="198" text-anchor="middle">16시</text><text class="lc-curve__tick" x="419.5" y="198" text-anchor="middle">18시</text><text class="lc-curve__tick" x="481.8" y="198" text-anchor="middle">20시</text><text class="lc-curve__tick" x="544.0" y="198" text-anchor="middle">22시</text><polyline class="lc-curve__line" points="46.0,20.5 108.2,18.9 170.5,17.2 232.8,15.6 295.0,15.6 357.2,15.6 419.5,15.6 481.8,15.6 544.0,15.6"/><g class="lc-curve__pt"><title>06시: 96%</title><circle class="lc-curve__hit" cx="46.0" cy="20.5" r="11"/><circle class="lc-curve__dot" cx="46.0" cy="20.5" r="4"/></g><g class="lc-curve__pt"><title>08시: 97%</title><circle class="lc-curve__hit" cx="108.2" cy="18.9" r="11"/><circle class="lc-curve__dot" cx="108.2" cy="18.9" r="4"/></g><g class="lc-curve__pt"><title>10시: 98%</title><circle class="lc-curve__hit" cx="170.5" cy="17.2" r="11"/><circle class="lc-curve__dot" cx="170.5" cy="17.2" r="4"/></g><g class="lc-curve__pt"><title>12시: 99%</title><circle class="lc-curve__hit" cx="232.8" cy="15.6" r="11"/><circle class="lc-curve__dot" cx="232.8" cy="15.6" r="4"/></g><g class="lc-curve__pt"><title>14시: 99%</title><circle class="lc-curve__hit" cx="295.0" cy="15.6" r="11"/><circle class="lc-curve__dot" cx="295.0" cy="15.6" r="4"/></g><g class="lc-curve__pt"><title>16시: 99%</title><circle class="lc-curve__hit" cx="357.2" cy="15.6" r="11"/><circle class="lc-curve__dot" cx="357.2" cy="15.6" r="4"/></g><g class="lc-curve__pt"><title>18시: 99%</title><circle class="lc-curve__hit" cx="419.5" cy="15.6" r="11"/><circle class="lc-curve__dot" cx="419.5" cy="15.6" r="4"/></g><g class="lc-curve__pt"><title>20시: 99%</title><circle class="lc-curve__hit" cx="481.8" cy="15.6" r="11"/><circle class="lc-curve__dot" cx="481.8" cy="15.6" r="4"/></g><g class="lc-curve__pt"><title>22시: 99%</title><circle class="lc-curve__hit" cx="544.0" cy="15.6" r="11"/><circle class="lc-curve__dot" cx="544.0" cy="15.6" r="4"/></g></svg>

??? note "시각별 값"

    | 06시 | 08시 | 10시 | 12시 | 14시 | 16시 | 18시 | 20시 | 22시 |
    |--:|--:|--:|--:|--:|--:|--:|--:|--:|
    | 96% | 97% | 98% | 99% | 99% | 99% | 99% | 99% | 99% |

## 관련 문서

- [생명체 전체 비교](index.md)
- [감지·추격](detection.md)
- [체력·공격·상태](combat.md)
- [폐기물: 가면](../scrap/index.md#알아-둘-것)
