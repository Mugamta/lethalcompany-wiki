# 육지 레비아탄 (Earth Leviathan)

**Earth Leviathan** · 외부 몬스터

땅속에서 다가와 솟아오르며 삼킵니다.

## 능력치

| 항목 | 값 |
|---|---|
| 체력 (Health) | 불가 |
| 공격력 | 즉사 |
| 공격 간격 | — |
| 이동속도 (m/s) | 4 |
| 파워 (Power level) · 최대 | 2 · 3 |
| 섬광탄·잽건 | **안 통함** |
| [레이더 점](../ship/index.md#몬스터-점-크기) (지름 m) | 8.31 |

표 읽는 법은 [생명체](index.md#표-읽는-법)에 있습니다.

## 감지·추격

- 15m 안에 있는 가장 가까운 플레이어를 노립니다. 다음 플레이어는 빼고 고릅니다.
    - 함선 안(`isInHangarShipRoom`)이나 함선 바닥 위(`isInElevator`)
    - 함선 주변 스폰 금지 지점(`SpawnDenialPoint`) 10m 안
- 대상이 4m 안에 오면 AI 주기(0.35초, 프리팹 값)마다 17% 확률로 솟아오릅니다.
    - 이 판정은 추격 타이머가 1.5초 미만일 때만 합니다.
    - 함선 실내 9m 안에서는 솟아오르지 않습니다.
- **포기**: AI 주기마다 가장 가까운 대상 후보가 **19m** 넘게 떨어져 있으면 바로 포기합니다.
    - 그 밖에도 대상이 22m 넘게 멀어지거나 함선에 들어간 상태가 6초 이어지면 포기하지만, 보통은 19m 조건이 먼저 걸립니다.

## 삼키기

- 솟아올라 있는 동안 닿은 플레이어는 **즉사**합니다. **시체 (Body)가 남지 않습니다.**
- 사다리 등 다른 동작 중이어도 끊고 삼킵니다.
- 다른 몬스터에게 붙잡혀 있는 사람(`inAnimationWithEnemy`)은 삼키지 않습니다.

## 솟아오르는 방향

- 가장 트인 쪽에서 ±45° 무작위 방향으로 솟아오릅니다.
- 날아갈 길(반지름 5m)에 걸리는 것이 **자연 지형**뿐이어야 합니다.
    - 자연 지형 = 지형과 자연 표면 태그가 붙은 것. 레벨 12는 바위도 포함합니다.
    - 건물·구조물이 걸리면 60°씩 돌려 6방향까지 해 봅니다.
- 6방향이 모두 막히면 **솟아오르지 않습니다.** 큰 구조물 바로 옆은 비교적 안전합니다.
- 솟아오를 때와 처박힐 때 밖에 있는 사람은 화면이 흔들립니다(27m 안 크게, 50·90·120m 안 점점 약하게).

## 솟아오른 뒤

솟아오른다고 사라지지 않습니다. 동작이 끝나면 착지한 곳에서 다시 땅속으로 다닙니다.

| 단계 | 시간 |
|---|---|
| 땅이 울림 (아직 안 솟음) | 1 · 1.33 · 1.67 · 2초 중 하나 |
| 솟아올라 포물선으로 날아가 땅에 처박힘 | 애니메이션 길이 |
| 처박힌 뒤 | 10초 |

- 동작하는 동안은 AI가 멈춥니다(`inSpecialAnimation`). 추적도, 다시 솟아오르기도 하지 않습니다.
- 동작이 끝나면 몸이 착지 지점으로 옮겨집니다. 솟은 자리에서 **약 100m 앞**입니다(프리팹 `LandingPosition`).
    - 그 아래 8m 안 NavMesh로, 없으면 가장 가까운 AI 노드로 갑니다.
- **쿨타임은 따로 없습니다.** 땅속으로 돌아오자마자 15m 안 사람을 다시 노리고, 4m 안이면 바로 또 솟아오를 수 있습니다.

### 레이더에서

- 레이더 점(`MapDot`)은 날아가는 몸이 아니라 본체 위치에 붙어 있습니다. 솟아올라 날아가는 동안에도 점은 **솟은 자리에 그대로** 있습니다.
- 동작이 끝나는 순간 점이 약 100m 앞 착지 지점으로 **순간이동**합니다.
    - 레이더 화면은 세로 60m(중심에서 30m)만 보여서([모니터](../ship/index.md#몬스터-점-크기)) 점이 화면 밖으로 나가 사라진 것처럼 보입니다.
    - 걸어서 다시 가까이 오면 보입니다.

## 다른 몬스터

솟아올라 있는 동안 닿은 몬스터는 **그 자리에서 사라집니다**(제거). 처치할 수 없는 몬스터도 사라집니다.

- 사라지는 몬스터: [올드 버드](old-bird.md), [회로 벌](circuit-bees.md)처럼 처치할 수 없는 몬스터를 포함해 바깥 몬스터 거의 모두
- 안 사라지는 몬스터 (에셋 `canBeDestroyed` 꺼짐)
    - [늪지 점액괴어](gunkfish.md): 사라지지 않고 **죽습니다**.
    - [위장 말벌](mask-hornets.md), [시체 증식종](cadaver-growths.md), [유령 소녀](ghost-girl.md): 아무 일도 없습니다.

## 여러 명일 때

- 15m 안 사람 중 **가장 가까운 사람**을 대상으로 다가옵니다.
- 솟아오를 때 닿은 사람은 대상이 아니어도 모두 삼켜집니다.

## 함선 지붕

지붕 위 사람은 "함선 바닥 위"지만 "함선 안"은 아닙니다. ([함선 지붕](../ship/index.md#함선-지붕))

- 지붕 위 사람은 **노리지 않습니다.** 지붕도 함선 범위 안이라 함선 바닥 위(`isInElevator`)로 칩니다.

## 등장 확률

- **하루 동안**: 그날 한 마리 이상 나올 확률입니다. 마감 첫날(D-3) ~ 마감날(D-0) 범위이며, 마감이 가까울수록 높습니다.
- **한 번 뽑을 때**: 외부 몬스터를 한 마리 뽑을 때 이 몬스터가 나올 확률입니다. (희귀도 × [시간 곡선](#시간대)) 시각에 따라 달라지면 범위로 적었습니다.
- 몬스터를 죽이지 않았다고 보고 계산했습니다. 계산 방법은 [시간대별 기대 스폰](../moons/forecast.md#계산-방법)에 있습니다.
- 표에 없는 위성에는 나오지 않습니다.

| 위성 | 하루 동안 | 하루 동안 (일식) | 한 번 뽑을 때 | 희귀도 |
|---|--:|--:|--:|--:|
| [어슈어런스](../moons/assurance.md) | 84 ~ 93% | 94% | 49% | 95 |
| [엠브리온](../moons/embrion.md) | 81 ~ 89% | 99% | 7 ~ 21% | 9 |
| [익스페리멘테이션](../moons/experimentation.md) | 52 ~ 64% | 88 ~ 89% | 41 ~ 43% | 56 |
| [오펜스](../moons/offense.md) | 50 ~ 56% | 61% | 18% | 37 |
| [아터피스](../moons/artifice.md) | 33% | 44% | 6 ~ 10% | 6 |
| [애더먼스](../moons/adamance.md) | 25 ~ 31% | 43 ~ 44% | 6 ~ 7% | 6 |
| [마치](../moons/march.md) | 22 ~ 26% | 29% | 5 ~ 6% | 10 |
| [다인](../moons/dine.md) | 22% | 28 ~ 29% | 8 ~ 10% | 10 |
| [타이탄](../moons/titan.md) | 10% | 11 ~ 12% | 3 ~ 4% | 4 |
| [보우](../moons/vow.md) | 7% | 8 ~ 9% | 3% | 7 |

### 시각별로 이미 나왔을 확률

그 시각의 스폰 배치까지 한 마리 이상 나왔을 확률입니다. 색이 진할수록 높습니다. (일식 아님, 마감 첫날(D-3) 기준)

| 위성 | 08시 | 10시 | 12시 | 14시 | 16시 | 18시 | 20시 | 22시 |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| [어슈어런스](../moons/assurance.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.31">10%</span> | <span class="lc-heat" style="--p:0.43">19%</span> | <span class="lc-heat" style="--p:0.52">27%</span> | <span class="lc-heat" style="--p:0.76">57%</span> | <span class="lc-heat" style="--p:0.92">84%</span> |
| [엠브리온](../moons/embrion.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.26">7%</span> | <span class="lc-heat" style="--p:0.58">33%</span> | <span class="lc-heat" style="--p:0.80">64%</span> | <span class="lc-heat" style="--p:0.89">80%</span> | <span class="lc-heat" style="--p:0.90">81%</span> |
| [익스페리멘테이션](../moons/experimentation.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.26">7%</span> | <span class="lc-heat" style="--p:0.49">24%</span> | <span class="lc-heat" style="--p:0.72">52%</span> |
| [오펜스](../moons/offense.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.19">4%</span> | <span class="lc-heat" style="--p:0.37">14%</span> | <span class="lc-heat" style="--p:0.47">22%</span> | <span class="lc-heat" style="--p:0.60">36%</span> | <span class="lc-heat" style="--p:0.70">50%</span> |
| [아터피스](../moons/artifice.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.12">2%</span> | <span class="lc-heat" style="--p:0.31">10%</span> | <span class="lc-heat" style="--p:0.48">23%</span> | <span class="lc-heat" style="--p:0.55">31%</span> | <span class="lc-heat" style="--p:0.57">33%</span> | <span class="lc-heat" style="--p:0.57">33%</span> |
| [애더먼스](../moons/adamance.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.10">1%</span> | <span class="lc-heat" style="--p:0.23">5%</span> | <span class="lc-heat" style="--p:0.35">12%</span> | <span class="lc-heat" style="--p:0.50">25%</span> |
| [마치](../moons/march.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.10">1%</span> | <span class="lc-heat" style="--p:0.24">6%</span> | <span class="lc-heat" style="--p:0.39">15%</span> | <span class="lc-heat" style="--p:0.47">22%</span> |
| [다인](../moons/dine.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.11">1%</span> | <span class="lc-heat" style="--p:0.23">5%</span> | <span class="lc-heat" style="--p:0.39">16%</span> | <span class="lc-heat" style="--p:0.47">22%</span> |
| [타이탄](../moons/titan.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.08">1%</span> | <span class="lc-heat" style="--p:0.16">3%</span> | <span class="lc-heat" style="--p:0.24">6%</span> | <span class="lc-heat" style="--p:0.29">9%</span> | <span class="lc-heat" style="--p:0.31">10%</span> |
| [보우](../moons/vow.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.07">0%</span> | <span class="lc-heat" style="--p:0.15">2%</span> | <span class="lc-heat" style="--p:0.22">5%</span> | <span class="lc-heat" style="--p:0.24">6%</span> | <span class="lc-heat" style="--p:0.26">7%</span> |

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
