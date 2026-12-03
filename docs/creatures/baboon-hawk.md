# 개코 매 (Baboon Hawk)

**Baboon Hawk** · 외부 몬스터

무리 지어 다니며 폐품을 둥지로 가져갑니다. 위협도에 따라 위협하거나 공격합니다.

## 능력치

| 항목 | 값 |
|---|---|
| 체력 | 4 |
| 공격력 | 20 |
| 공격 간격 | 0.5초 |
| 이동속도 (m/s) | 9~12 |
| 파워 · 최대 | 0.5 · 15 |
| 섬광탄·잽건 | 통함 |
| [레이더 점](../ship/index.md#몬스터-점-크기) (지름 m) | 1.52 |
| 상태 번호 | 2 공격/추격 |

표 읽는 법은 [생명체](index.md#표-읽는-법)에 있습니다.

## 감지·추격

- **감지 범위**: 정면 38m 앞을 중심으로 한 반경 40m 구.
- 가시성이 낮으면 10m / 20m / 16m 안에서만 알아챕니다.
- **대응 거리**: 위협도 × 6m (최대 25m) 안이면 위협하거나 공격합니다.
- 안개 날씨에는 시야 거리가 최대 30m로 잘립니다.
- 플레이어뿐 아니라 다른 몬스터와 가면 아이템도 **위협**으로 봅니다. ([위협](detection.md#위협-다른-몬스터도-보는-감지))

### 위협 판단

- 보이는 위협마다 [위협도](detection.md#위협도와-가시성)를 매깁니다.
    - 개코 매 쪽으로 1m 넘게 다가오면 +1, 가만히 있거나 물러나면 −1
    - 둥지 9m 안에 있는 위협은 관심도 +2
- **무리가 클수록 대담해집니다.** 무리 수만큼 겁이 줄어듭니다.
- 편한 거리(위협도 × 6m, 최대 25m)보다 가까우면 위협 자세를 취하고 싸움 게이지가 쌓입니다. 게이지가 7을 넘으면 달려들어 공격합니다.
- 겁이 많거나 체력이 3 이하면 물러납니다.
- 플레이어에게 맞으면 4초 동안 위협 자세로 바뀝니다.

## 공격

- 닿으면 **피해 20**, 0.5초마다. 사이에 벽이 있으면 안 맞습니다.
- 다른 종류의 몬스터와 닿으면 **피해 1**을 줍니다(0.75초마다). 처치할 수 없는 몬스터는 안 때립니다. 기절 중에는 안 때립니다.

## 둥지와 폐기물

- 무리가 함께 쓰는 **둥지**가 한 곳 있습니다. 둥지 오브젝트가 있으면 그 자리, 없으면 함선에서 30m 넘게 떨어진 바깥 AI 지점 근처입니다.
- 앞쪽 20m 안에 벽 없이 보이는 폐기물 중 **가치 4 이상**에서 가장 비싼 것을 노립니다.
- 줍지 않는 것
    - 벌집 (배회 벌 둥지)
    - 이미 둥지 8m 안에 있는 것
    - 플레이어나 다른 몬스터가 들고 있는 것
    - 함선 안 물건 (개코 매가 함선 안에 들어와 있으면 주움)
    - 겁이 많을 때(9 이상)
- 둥지 1~7m 안에 오면 내려놓습니다. 위협과 싸우기 시작하면 들고 있던 것을 떨어뜨립니다.
- 둥지에서 15~30초씩 쉽니다. 쉬는 동안은 눈에 덜 띕니다(가시성 0.6).
- [거대 딱따구리](giant-sapsucker.md)의 알도 주워 갑니다. 다만 딱따구리가 마지막으로 보인 곳 10m 안의 폐기물은 노리지 않습니다.

## 내는 소리

눈 없는 개가 들으면 이 몬스터 쪽으로 갑니다.

| 소리 | 범위 | 크기 | 개가 바로 분노 |
|---|--:|--:|--:|
| 충돌 | 8m | 0.7 | 8m 전부 |

## 여러 명일 때

- 사람마다 따로 위협도를 매기고, 대응 거리(위협도 × 6m)도 사람마다 다릅니다.
- **뭉쳐 다니면 위협도가 오릅니다.** 12m 안 다른 사람마다 +1이라, 무리가 작은 개코 매는 더 멀리서부터 경계하거나 피합니다. ([플레이어 위협도](detection.md#플레이어-위협도))
- 반대로 혼자 다니는 사람은 위협도가 낮아 다가와 덮치기 쉽습니다(혼자 플레이면 +1).

## 함선 지붕

지붕 위 사람은 "함선 바닥 위"지만 "함선 안"은 아닙니다. 몬스터는 바깥 사다리 링크(영역 7)를 걸을 수 있어야 지붕에 올라옵니다. ([함선 지붕](../ship/index.md#함선-지붕))

- 걸을 수 있는 영역에 7번이 있어 **바깥 사다리로 지붕에 올라옵니다.**
- 지붕 위 사람은 함선 안이 아니라 위협도 +1이 없습니다.

## 등장 확률

- **하루 동안**: 그날 한 마리 이상 나올 확률입니다. 마감 첫날(D-3) ~ 마감날(D-0) 범위이며, 마감이 가까울수록 높습니다.
- **한 번 뽑을 때**: 외부 몬스터를 한 마리 뽑을 때 이 몬스터가 나올 확률입니다. (희귀도 × [시간 곡선](#시간대)) 시각에 따라 달라지면 범위로 적었습니다.
- 몬스터를 죽이지 않았다고 보고 계산했습니다. 계산 방법은 [시간대별 기대 스폰](../moons/forecast.md#계산-방법)에 있습니다.
- 표에 없는 위성에는 나오지 않습니다.

| 위성 | 하루 동안 | 하루 동안 (일식) | 한 번 뽑을 때 | 희귀도 |
|---|--:|--:|--:|--:|
| [애더먼스](../moons/adamance.md) | 90 ~ 96% | 99% | 55 ~ 60% | 52 |
| [오펜스](../moons/offense.md) | 70 ~ 78% | 79% | 28 ~ 29% | 60 |
| [마치](../moons/march.md) | 67 ~ 80% | 83% | 19 ~ 20% | 35 |
| [아터피스](../moons/artifice.md) | 63% | 66 ~ 68% | 7 ~ 12% | 7 |
| [보우](../moons/vow.md) | 56 ~ 62% | 63 ~ 64% | 9 ~ 10% | 22 |
| [어슈어런스](../moons/assurance.md) | 32 ~ 38% | 38% | 10% | 20 |

### 시각별로 이미 나왔을 확률

그 시각의 스폰 배치까지 한 마리 이상 나왔을 확률입니다. 색이 진할수록 높습니다. (일식 아님, 마감 첫날(D-3) 기준)

| 위성 | 08시 | 10시 | 12시 | 14시 | 16시 | 18시 | 20시 | 22시 |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| [애더먼스](../moons/adamance.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.34">11%</span> | <span class="lc-heat" style="--p:0.59">35%</span> | <span class="lc-heat" style="--p:0.81">65%</span> | <span class="lc-heat" style="--p:0.95">90%</span> |
| [오펜스](../moons/offense.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.24">6%</span> | <span class="lc-heat" style="--p:0.45">21%</span> | <span class="lc-heat" style="--p:0.58">33%</span> | <span class="lc-heat" style="--p:0.72">52%</span> | <span class="lc-heat" style="--p:0.83">70%</span> |
| [마치](../moons/march.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.20">4%</span> | <span class="lc-heat" style="--p:0.45">20%</span> | <span class="lc-heat" style="--p:0.68">46%</span> | <span class="lc-heat" style="--p:0.82">67%</span> |
| [아터피스](../moons/artifice.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.13">2%</span> | <span class="lc-heat" style="--p:0.34">12%</span> | <span class="lc-heat" style="--p:0.59">35%</span> | <span class="lc-heat" style="--p:0.74">55%</span> | <span class="lc-heat" style="--p:0.79">62%</span> | <span class="lc-heat" style="--p:0.79">63%</span> |
| [보우](../moons/vow.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.13">2%</span> | <span class="lc-heat" style="--p:0.29">8%</span> | <span class="lc-heat" style="--p:0.54">29%</span> | <span class="lc-heat" style="--p:0.66">44%</span> | <span class="lc-heat" style="--p:0.75">56%</span> |
| [어슈어런스](../moons/assurance.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.14">2%</span> | <span class="lc-heat" style="--p:0.20">4%</span> | <span class="lc-heat" style="--p:0.24">6%</span> | <span class="lc-heat" style="--p:0.42">18%</span> | <span class="lc-heat" style="--p:0.56">32%</span> |

시각은 스폰 배치의 곡선 시각이라 실제로 나오는 시각과 조금 다릅니다. ([그래프 읽는 법](../moons/forecast.md#그래프-읽는-법))

## 시간대

그 시각에 희귀도가 몇 %로 적용되는지입니다. (100% = 그대로, 0% = 안 나옴) 자세한 설명은 [생명체](index.md#시간대)에 있습니다.

하루 내내 **100%**(그대로)입니다. 시각에 따라 달라지지 않습니다.

??? note "시각별 값"

    | 06시 | 08시 | 10시 | 12시 | 14시 | 16시 | 18시 | 20시 | 22시 |
    |--:|--:|--:|--:|--:|--:|--:|--:|--:|
    | 100% | 100% | 100% | 100% | 100% | 100% | 100% | 100% | 100% |

## 관련 문서

- [생명체 전체 비교](index.md)
- [감지·추격](detection.md)
- [체력·공격·상태](combat.md)
