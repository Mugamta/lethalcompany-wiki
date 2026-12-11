# 튤립 뱀 (Tulip Snake)

**Tulip Snake** · 주간 몬스터

머리에 달라붙어 플레이어를 들어 올립니다. 피해는 주지 않습니다.

## 능력치

| 항목 | 값 |
|---|---|
| 체력 (Health) | 3 |
| 공격력 | 없음 (들어 올림) |
| 공격 간격 | — |
| 이동속도 (m/s) | 4.5~7 |
| 파워 (Power level) · 최대 | 0.5 · 12 |
| 섬광탄·잽건 | **안 통함** |
| [레이더 점](../ship/index.md#몬스터-점-크기) (지름 m) | 0.38 |

표 읽는 법은 [생명체](index.md#표-읽는-법)에 있습니다.

## 감지·추격

- 시야 110° / 25m (3m 무관)
- 머리에 달라붙어 플레이어를 들어 올립니다. 피해는 주지 않습니다.
- 12~22m 안에서 대상이 보이면 0.25~1.1초마다 대상에게 **뛰어듭니다.**
- 대상이 35m 넘게 멀어지거나 3초 동안 안 보이면 포기합니다.
- **한 대만 맞아도 죽습니다.** 체력과 상관없이 맞으면 바로 처치됩니다.

## 들어 올리기

- 한 마리가 붙으면 무게 (Weight)가 0.03(약 3lb) 늘 뿐입니다.
- **두 마리 이상** 붙어 날갯짓하면 플레이어를 들어 올립니다. 제트팩처럼 날지만 방향이 마구 흔들립니다.
- 직접 피해는 없지만, 높이 들렸다가 떨어지면 **낙하 피해 (Fall damage)**로 죽을 수 있습니다.
- 들어 올리는 힘은 붙은 뱀 수 × 4까지 초당 1.7씩 오릅니다.
- 날갯짓 주기: 한 마리만 붙어 있으면 0.6~4초 간격으로 짧게, 여럿이면 6~15초(20%는 6~25초) 쉬다가 4~9초 동안 날갯짓합니다.
- 붙은 사람이 피해를 입으면 머리에 붙은 뱀이 떨어집니다.
- **30~60초** 붙어 있다가 저절로 떨어집니다. 다른 몬스터에게 잡히거나, 함선 바닥 위에서 함선이 떠날 때도 떨어집니다.
- 떨어진 뒤 15초 동안은 먼 곳으로 7m/s로 달아나고, 4초 동안은 다시 달라붙지 않습니다.
- 붙은 사람이 순간이동하면 같이 따라옵니다. ([순간이동되는 순간](../ship/index.md#순간이동되는-순간))

## 함선 지붕

지붕 위 사람은 "함선 바닥 위"지만 "함선 안"은 아닙니다. 몬스터는 바깥 사다리 링크(영역 7)를 걸을 수 있어야 지붕에 올라옵니다. ([함선 지붕](../ship/index.md#함선-지붕))

- 걸을 수 있는 영역에 7번이 있어 **바깥 사다리로 지붕에 올라옵니다.**
- 땅에서 뛰어오르면 출발 높이에서 최대 약 1.7m(`leapVerticalMultiplier`, 프리팹 값) 오르고, 몸 판정은 약 0.5m라 지붕에 닿지 않습니다.
- 날다가 함선 벽에 부딪히면 그 자리에서 떨어집니다.

## 떠날 때

- 주간 몬스터라 정해진 시각이 지나면 날아가 4초 뒤 사라집니다. 기절 (Stun) 중이면 떠나지 않습니다.

## 내는 소리

눈 없는 개가 들으면 이 몬스터 쪽으로 갑니다.

| 소리 | 범위 | 크기 | 개가 바로 분노 |
|---|--:|--:|--:|
| 웃음 | 10m | 0.7 | 10m 전부 |

- 웃음은 2~15초마다 냅니다. 날갯짓 중에는 2배 자주 냅니다.

## 여러 명일 때

- **이미 뱀이 붙어 있는 사람**을 먼저 노립니다.
    - 쫓던 사람에게 아직 뱀이 없는데, 시야 안에 뱀이 붙은 다른 사람이 있으면 그쪽으로 바꿉니다.
    - 그래서 뱀들이 한 사람에게 몰립니다. 두 마리 이상 붙어야 들어 올리므로, 한 사람이 들려 가기 쉽습니다.
- 뱀이 붙은 사람이 없으면 시야 안 사람 중 다른 몬스터에게 잡혀 있지 않은 사람을 노립니다.

## 등장 확률

- **하루 동안**: 그날 한 마리 이상 나올 확률입니다. 주간 몬스터는 날씨·마감과 관계없습니다.
- **한 번 뽑을 때**: 주간 몬스터를 한 마리 뽑을 때 이 몬스터가 나올 확률입니다. (희귀도 × [시간 곡선](#시간대)) 시각에 따라 달라지면 범위로 적었습니다.
- 몬스터를 죽이지 않았다고 보고 계산했습니다. 계산 방법은 [시간대별 기대 스폰](../moons/forecast.md#계산-방법)에 있습니다.
- 표에 없는 위성에는 나오지 않습니다.

| 위성 | 하루 동안 | 한 번 뽑을 때 | 희귀도 |
|---|--:|--:|--:|
| [애더먼스](../moons/adamance.md) | 78% | 4 ~ 15% | 7 |
| [보우](../moons/vow.md) | 30% | 1 ~ 4% | 3 |
| [아터피스](../moons/artifice.md) | 9% | 2 ~ 7% | 5 |
| [어슈어런스](../moons/assurance.md) | 4% | 1 ~ 4% | 3 |
| [마치](../moons/march.md) | 1% 미만 | 1% 미만 | 1 |

### 시각별로 이미 나왔을 확률

그 시각의 스폰 배치까지 한 마리 이상 나왔을 확률입니다. 색이 진할수록 높습니다. (주간 몬스터는 날씨·마감과 관계없습니다)

| 위성 | 08시 | 10시 | 12시 | 14시 | 16시 | 18시 | 20시 | 22시 |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| [애더먼스](../moons/adamance.md) | <span class="lc-heat" style="--p:0.43">18%</span> | <span class="lc-heat" style="--p:0.60">36%</span> | <span class="lc-heat" style="--p:0.69">47%</span> | <span class="lc-heat" style="--p:0.83">68%</span> | <span class="lc-heat" style="--p:0.88">78%</span> | <span class="lc-heat" style="--p:0.88">78%</span> | <span class="lc-heat" style="--p:0.88">78%</span> | <span class="lc-heat" style="--p:0.88">78%</span> |
| [보우](../moons/vow.md) | <span class="lc-heat" style="--p:0.14">2%</span> | <span class="lc-heat" style="--p:0.26">7%</span> | <span class="lc-heat" style="--p:0.32">10%</span> | <span class="lc-heat" style="--p:0.51">26%</span> | <span class="lc-heat" style="--p:0.55">30%</span> | <span class="lc-heat" style="--p:0.55">30%</span> | <span class="lc-heat" style="--p:0.55">30%</span> | <span class="lc-heat" style="--p:0.55">30%</span> |
| [아터피스](../moons/artifice.md) | <span class="lc-heat" style="--p:0.15">2%</span> | <span class="lc-heat" style="--p:0.24">6%</span> | <span class="lc-heat" style="--p:0.29">8%</span> | <span class="lc-heat" style="--p:0.30">9%</span> | <span class="lc-heat" style="--p:0.30">9%</span> | <span class="lc-heat" style="--p:0.30">9%</span> | <span class="lc-heat" style="--p:0.30">9%</span> | <span class="lc-heat" style="--p:0.30">9%</span> |
| [어슈어런스](../moons/assurance.md) | <span class="lc-heat" style="--p:0.19">4%</span> | <span class="lc-heat" style="--p:0.19">4%</span> | <span class="lc-heat" style="--p:0.19">4%</span> | <span class="lc-heat" style="--p:0.19">4%</span> | <span class="lc-heat" style="--p:0.19">4%</span> | <span class="lc-heat" style="--p:0.19">4%</span> | <span class="lc-heat" style="--p:0.19">4%</span> | <span class="lc-heat" style="--p:0.19">4%</span> |
| [마치](../moons/march.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> |

시각은 스폰 배치의 곡선 시각이라 실제로 나오는 시각과 조금 다릅니다. ([그래프 읽는 법](../moons/forecast.md#그래프-읽는-법))

## 시간대

그 시각에 희귀도가 몇 %로 적용되는지입니다. (100% = 그대로, 0% = 안 나옴) 자세한 설명은 [생명체](index.md#시간대)에 있습니다.

이른 시간에는 **49%**로 낮고, 늦을수록 올라갑니다.

<svg class="lc-curve" viewBox="0 0 560 210" role="img" aria-label="시간 곡선: 6시 49%, 8시 65%, 10시 80%, 12시 87%, 14시 92%, 16시 95%, 18시 97%, 20시 99%, 22시 100%"><line class="lc-curve__grid" x1="46" x2="544" y1="176.0" y2="176.0"/><text class="lc-curve__tick" x="40" y="180.0" text-anchor="end">0%</text><line class="lc-curve__grid" x1="46" x2="544" y1="95.0" y2="95.0"/><text class="lc-curve__tick" x="40" y="99.0" text-anchor="end">50%</text><line class="lc-curve__base" x1="46" x2="544" y1="14.0" y2="14.0"/><text class="lc-curve__tick" x="40" y="18.0" text-anchor="end">100%</text><text class="lc-curve__tick" x="46.0" y="198" text-anchor="middle">06시</text><text class="lc-curve__tick" x="108.2" y="198" text-anchor="middle">08시</text><text class="lc-curve__tick" x="170.5" y="198" text-anchor="middle">10시</text><text class="lc-curve__tick" x="232.8" y="198" text-anchor="middle">12시</text><text class="lc-curve__tick" x="295.0" y="198" text-anchor="middle">14시</text><text class="lc-curve__tick" x="357.2" y="198" text-anchor="middle">16시</text><text class="lc-curve__tick" x="419.5" y="198" text-anchor="middle">18시</text><text class="lc-curve__tick" x="481.8" y="198" text-anchor="middle">20시</text><text class="lc-curve__tick" x="544.0" y="198" text-anchor="middle">22시</text><line class="lc-curve__leave" x1="337.0" x2="337.0" y1="14" y2="176"/><text class="lc-curve__note" x="342.0" y="26" text-anchor="start">15:21 떠남</text><polyline class="lc-curve__line" points="46.0,96.6 108.2,70.7 170.5,46.4 232.8,35.1 295.0,27.0 357.2,22.1 419.5,18.9 481.8,15.6 544.0,14.0"/><g class="lc-curve__pt"><title>06시: 49%</title><circle class="lc-curve__hit" cx="46.0" cy="96.6" r="11"/><circle class="lc-curve__dot" cx="46.0" cy="96.6" r="4"/></g><g class="lc-curve__pt"><title>08시: 65%</title><circle class="lc-curve__hit" cx="108.2" cy="70.7" r="11"/><circle class="lc-curve__dot" cx="108.2" cy="70.7" r="4"/></g><g class="lc-curve__pt"><title>10시: 80%</title><circle class="lc-curve__hit" cx="170.5" cy="46.4" r="11"/><circle class="lc-curve__dot" cx="170.5" cy="46.4" r="4"/></g><g class="lc-curve__pt"><title>12시: 87%</title><circle class="lc-curve__hit" cx="232.8" cy="35.1" r="11"/><circle class="lc-curve__dot" cx="232.8" cy="35.1" r="4"/></g><g class="lc-curve__pt"><title>14시: 92%</title><circle class="lc-curve__hit" cx="295.0" cy="27.0" r="11"/><circle class="lc-curve__dot" cx="295.0" cy="27.0" r="4"/></g><g class="lc-curve__pt"><title>16시: 95%</title><circle class="lc-curve__hit" cx="357.2" cy="22.1" r="11"/><circle class="lc-curve__dot" cx="357.2" cy="22.1" r="4"/></g><g class="lc-curve__pt"><title>18시: 97%</title><circle class="lc-curve__hit" cx="419.5" cy="18.9" r="11"/><circle class="lc-curve__dot" cx="419.5" cy="18.9" r="4"/></g><g class="lc-curve__pt"><title>20시: 99%</title><circle class="lc-curve__hit" cx="481.8" cy="15.6" r="11"/><circle class="lc-curve__dot" cx="481.8" cy="15.6" r="4"/></g><g class="lc-curve__pt"><title>22시: 100%</title><circle class="lc-curve__hit" cx="544.0" cy="14.0" r="11"/><circle class="lc-curve__dot" cx="544.0" cy="14.0" r="4"/></g></svg>

??? note "시각별 값"

    | 06시 | 08시 | 10시 | 12시 | 14시 | 16시 | 18시 | 20시 | 22시 | 떠남 |
    |--:|--:|--:|--:|--:|--:|--:|--:|--:|---|
    | 49% | 65% | 80% | 87% | 92% | 95% | 97% | 99% | 100% | 15:21 |

주간 몬스터는 "떠남" 시각이 지나면 떠나고, 그 뒤로는 스폰되지도 않습니다.

## 관련 문서

- [생명체 전체 비교](index.md)
- [감지·추격](detection.md)
- [체력·공격·상태](combat.md)
