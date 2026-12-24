# 페이오파 (Feiopar)

**Feiopar** · 외부 몬스터

나무 위에서 노리다 덮칩니다.

## 능력치

| 항목 | 값 |
|---|---|
| 체력 (Health) | 4 |
| 공격력 | 7 + 밀쳐냄 |
| 공격 간격 | 0.4초에 2번 (할퀴기마다) |
| 이동속도 (m/s) | 14~24 · 공격 23 |
| 파워 (Power level) · 최대 | 2 · 6 |
| 섬광탄·잽건 | 통함 |
| [레이더 점](../ship/index.md#몬스터-점-크기) (지름 m) | 0.47 |
| 상태 번호 | 2 공격 (나무 위가 아니면 0도 공격) |

표 읽는 법은 [생명체](index.md#표-읽는-법)에 있습니다.

## 감지·추격

- 나무 위에서 대상을 노리다 덮칩니다.
- 안개 (Foggy) 날씨에도 시야가 잘리지 않는 유일한 외부 몬스터입니다.
    - 대신 안개 날에는 플레이어가 멀리서 나무를 봐도 "들켰다"로 치지 않습니다. 가까이서 본 것만 셉니다.

### 노리는 대상

- 바깥에 있는 플레이어 중 **가장 가까운 사람**을 노립니다.
- 그 사람 10m 안에 다른 몬스터가 있고, 그 몬스터들의 [위협도](detection.md#위협도와-가시성) 합이 **6 이상**이면 그 사람은 건너뜁니다.
    - 예: 눈 없는 개 한 마리(5) + 개코 매 한 마리(1~3) 근처에 있는 사람은 안 노립니다.
- 함선 문이 닫혀 있으면 함선 안 사람은 노리지 않습니다.
    - 공격 중이어도 대상이 문 닫힌 함선 안에 들어가면 그만둡니다.
- 늪 (Quicksand)에 많이 가라앉은 사람(0.73 이상)은 노리지 않습니다.

### 쳐다보면

- 노려지는 동안 플레이어가 쳐다보면 "들킨 정도"가 쌓입니다.
    - 2를 넘으면 나무 뒤 등 숨을 곳으로 재빨리 숨습니다(14m/s).
    - 16이 되면 포기하고 물러납니다.
- **3.5m 안에서 눈이 마주치면**(정면 25° 안) 바로 덮칩니다.
- 아무도 안 보는 사이 **2.5m 안**까지 오면 바로 덮칩니다.

### 나무에서 내려오는 때

나무에 매달려 있을 때 약 0.75~1.25초마다 확인합니다(`PumaAI.RunTreeMode`). 다음이면 땅으로 뛰어내려 다가옵니다(상태 1).

- **나무 밑에서 올려다봄**: 누가 그 나무 **4.5m 안**에서 페이오파를 정면 36° 안에 두고 보면 분노 수치가 0.23씩 쌓입니다(최대 0.45).
    - 0.45가 되면 내려옵니다. 즉 나무 밑에서 **두 번 연속** 올려다보이면 내려옵니다.
    - 아무도 나무 밑에서 안 보면 한 번에 0.12씩 줄어듭니다.
- **대상이 다른 곳을 봄**: 한동안 숨어 있던 뒤 아래 조건이면 내려옵니다.
    - 대상이 나무 60m 안에 있고, 나무에서 70° 넘게 고개를 돌리고 있음

### 겁먹기

- 4~9m 거리에서 페이오파 쪽으로 **달려오면** 겁이 쌓입니다. 다 차면 달아납니다.
- 땅에 내려와 있을 때, 페이오파를 보고 있는 플레이어의 위협도가 높으면 놀랍니다.
    - 16m 안 위협도 9 이상, 또는 12m 안 7 이상
    - 이미 놀란 상태면 22m 안 5 이상, 12m 안 3 이상, 7.5m 안이면 누구든
- 공격 중에도 겁이 0.8 이상 차면 그만둡니다.
- 공격을 시작하고 5초가 지났는데 2초 동안 한 번도 못 할퀴면 그만둡니다.

## 맞으면

- 다가오거나 공격하는 중(상태 1·2)에 맞으면 그만두고 상태 0으로 돌아갑니다.
- 나무에 매달린 채 죽으면 땅으로 떨어집니다.

## 공격 간격

코드에 간격 값이 없고, 할퀴기 애니메이션이 간격을 정합니다.

- 할퀴기 동작(`PumaAttack2`)은 **0.4초**짜리이고 대상이 6m 안에 있는 동안 반복합니다.
- 한 번 돌 때마다 발톱을 **두 번** 휘두릅니다(0.13초, 0.28초 시점).
- 휘두를 때마다 피해 1번이 "장전"되고, 3초 안에 판정 상자에 닿으면 피해 7 + 밀쳐냄입니다.
    - 장전은 쌓이지 않아, 한 번 닿으면 다음 휘두름을 기다려야 합니다.
- 플레이어 쪽에 무적 시간이 없어서 **계속 붙어 있으면 초당 5번, 초당 피해 35**입니다.

| 체력 100에서 | 할퀴기 수 | 계속 붙어 있을 때 |
|---|--:|--:|
| 빈사(체력 10 미만) | 13번 | 약 2.5초 |
| 사망 | 15번 | 약 2.9초 |

- 체력이 7 이하일 때 맞아도 빈사가 아니면 죽지 않고 5가 남는 규칙 때문에 15번이 됩니다(100 → … → 9 빈사 → 2 → 사망).
- 시간은 할퀴기 동작이 시작된 때부터입니다. 덮치며 달려오는 동안(`PumaRun`·`PumaAttack1`)은 휘두르지 않습니다.
- 위 값은 **최대치**입니다. 맞을 때마다 밀려나므로(힘 2 + 무작위 0~10) 실제로는 모든 휘두름이 맞지는 않습니다.
    - 페이오파는 공격 중 23m/s로 쫓아오고 2.6m 앞에서 멈춥니다.
- 닿았는지와 휘두른 시점 모두 맞는 사람 컴퓨터 기준입니다.

## 여러 명일 때

- **보는 사람이 많을수록 빨리 숨습니다.** 나무 위에서 노리는 동안 "들킨 정도"는 보고 있는 사람 수만큼 더 빨리 쌓입니다.
- 6초 넘게 **아무도** 가까이서 보지 않으면 곧장 다가옵니다. 대상이 아닌 사람이 봐도 막을 수 있습니다.
- 노리는 중에는 다른 사람이 **8m** 넘게 더 가까워야 대상이 바뀝니다(나무를 고를 때는 4m).
- 뭉쳐 다니면 [플레이어 위협도](detection.md#플레이어-위협도)가 오릅니다(12m 안 사람마다 +1). 페이오파를 보고 있는 사람의 위협도가 높으면 더 잘 놀랍니다.

## 함선 지붕

지붕 위 사람은 "함선 바닥 위"지만 "함선 안"은 아닙니다. ([함선 지붕](../ship/index.md#함선-지붕))

- **바깥 사다리로 지붕에 올라옵니다.** 걸을 수 있는 영역에 사다리 링크(영역 7)가 있습니다.
- 지붕 위 사람은 함선 안이 아니라 문을 닫아도 **노립니다.**
- 할퀴기 판정 높이는 약 2.3m라 땅에서는 지붕에 닿지 않습니다. 올라와야 할큅니다.

## 등장 확률

- **하루 동안**: 그날 한 마리 이상 나올 확률입니다. 마감 첫날(D-3) ~ 마감날(D-0) 범위이며, 마감이 가까울수록 높습니다.
- **한 번 뽑을 때**: 외부 몬스터를 한 마리 뽑을 때 이 몬스터가 나올 확률입니다. (희귀도 × [시간 곡선](#시간대)) 시각에 따라 달라지면 범위로 적었습니다.
- 몬스터를 죽이지 않았다고 보고 계산했습니다. 계산 방법은 [시간대별 기대 스폰](../moons/forecast.md#계산-방법)에 있습니다.
- 표에 없는 위성에는 나오지 않습니다.

| 위성 | 하루 동안 | 하루 동안 (일식) | 한 번 뽑을 때 | 희귀도 |
|---|--:|--:|--:|--:|
| [보우](../moons/vow.md) | 74 ~ 78% | 81 ~ 82% | 42 ~ 52% | 100 |
| [마치](../moons/march.md) | 51 ~ 59% | 67% | 14 ~ 18% | 28 |

### 시각별로 이미 나왔을 확률

그 시각의 스폰 배치까지 한 마리 이상 나왔을 확률입니다. 색이 진할수록 높습니다. (일식 아님, 마감 첫날(D-3) 기준)

| 위성 | 08시 | 10시 | 12시 | 14시 | 16시 | 18시 | 20시 | 22시 |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| [보우](../moons/vow.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.28">8%</span> | <span class="lc-heat" style="--p:0.53">28%</span> | <span class="lc-heat" style="--p:0.73">53%</span> | <span class="lc-heat" style="--p:0.81">66%</span> | <span class="lc-heat" style="--p:0.86">74%</span> |
| [마치](../moons/march.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.17">3%</span> | <span class="lc-heat" style="--p:0.41">17%</span> | <span class="lc-heat" style="--p:0.61">37%</span> | <span class="lc-heat" style="--p:0.72">51%</span> |

시각은 스폰 배치의 곡선 시각이라 실제로 나오는 시각과 조금 다릅니다. ([그래프 읽는 법](../moons/forecast.md#그래프-읽는-법))

## 시간대

그 시각에 희귀도가 몇 %로 적용되는지입니다. (100% = 그대로, 0% = 안 나옴) 자세한 설명은 [생명체](index.md#시간대)에 있습니다.

가장 높을 때 **115%**(06시)로 평소보다 더 잘 뽑힙니다. 늦을수록 낮아져 22시에는 **96%**입니다.

<svg class="lc-curve" viewBox="0 0 560 210" role="img" aria-label="시간 곡선: 6시 115%, 8시 113%, 10시 112%, 12시 110%, 14시 108%, 16시 107%, 18시 105%, 20시 103%, 22시 96%"><line class="lc-curve__grid" x1="46" x2="544" y1="176.0" y2="176.0"/><text class="lc-curve__tick" x="40" y="180.0" text-anchor="end">0%</text><line class="lc-curve__grid" x1="46" x2="544" y1="108.5" y2="108.5"/><text class="lc-curve__tick" x="40" y="112.5" text-anchor="end">50%</text><line class="lc-curve__base" x1="46" x2="544" y1="41.0" y2="41.0"/><text class="lc-curve__tick" x="40" y="45.0" text-anchor="end">100%</text><text class="lc-curve__tick" x="46.0" y="198" text-anchor="middle">06시</text><text class="lc-curve__tick" x="108.2" y="198" text-anchor="middle">08시</text><text class="lc-curve__tick" x="170.5" y="198" text-anchor="middle">10시</text><text class="lc-curve__tick" x="232.8" y="198" text-anchor="middle">12시</text><text class="lc-curve__tick" x="295.0" y="198" text-anchor="middle">14시</text><text class="lc-curve__tick" x="357.2" y="198" text-anchor="middle">16시</text><text class="lc-curve__tick" x="419.5" y="198" text-anchor="middle">18시</text><text class="lc-curve__tick" x="481.8" y="198" text-anchor="middle">20시</text><text class="lc-curve__tick" x="544.0" y="198" text-anchor="middle">22시</text><polyline class="lc-curve__line" points="46.0,20.8 108.2,23.5 170.5,24.8 232.8,27.5 295.0,30.2 357.2,31.5 419.5,34.2 481.8,36.9 544.0,46.4"/><g class="lc-curve__pt"><title>06시: 115%</title><circle class="lc-curve__hit" cx="46.0" cy="20.8" r="11"/><circle class="lc-curve__dot" cx="46.0" cy="20.8" r="4"/></g><g class="lc-curve__pt"><title>08시: 113%</title><circle class="lc-curve__hit" cx="108.2" cy="23.5" r="11"/><circle class="lc-curve__dot" cx="108.2" cy="23.5" r="4"/></g><g class="lc-curve__pt"><title>10시: 112%</title><circle class="lc-curve__hit" cx="170.5" cy="24.8" r="11"/><circle class="lc-curve__dot" cx="170.5" cy="24.8" r="4"/></g><g class="lc-curve__pt"><title>12시: 110%</title><circle class="lc-curve__hit" cx="232.8" cy="27.5" r="11"/><circle class="lc-curve__dot" cx="232.8" cy="27.5" r="4"/></g><g class="lc-curve__pt"><title>14시: 108%</title><circle class="lc-curve__hit" cx="295.0" cy="30.2" r="11"/><circle class="lc-curve__dot" cx="295.0" cy="30.2" r="4"/></g><g class="lc-curve__pt"><title>16시: 107%</title><circle class="lc-curve__hit" cx="357.2" cy="31.5" r="11"/><circle class="lc-curve__dot" cx="357.2" cy="31.5" r="4"/></g><g class="lc-curve__pt"><title>18시: 105%</title><circle class="lc-curve__hit" cx="419.5" cy="34.2" r="11"/><circle class="lc-curve__dot" cx="419.5" cy="34.2" r="4"/></g><g class="lc-curve__pt"><title>20시: 103%</title><circle class="lc-curve__hit" cx="481.8" cy="36.9" r="11"/><circle class="lc-curve__dot" cx="481.8" cy="36.9" r="4"/></g><g class="lc-curve__pt"><title>22시: 96%</title><circle class="lc-curve__hit" cx="544.0" cy="46.4" r="11"/><circle class="lc-curve__dot" cx="544.0" cy="46.4" r="4"/></g></svg>

??? note "시각별 값"

    | 06시 | 08시 | 10시 | 12시 | 14시 | 16시 | 18시 | 20시 | 22시 |
    |--:|--:|--:|--:|--:|--:|--:|--:|--:|
    | 115% | 113% | 112% | 110% | 108% | 107% | 105% | 103% | 96% |

## 관련 문서

- [생명체 전체 비교](index.md)
- [감지·추격](detection.md)
- [체력·공격·상태](combat.md)
