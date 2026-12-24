# 맨이터 (Maneater)

**Maneater** · 실내 몬스터

아기일 때는 울며 관찰하고, 자라면 성체가 되어 쫓아옵니다.

## 능력치

| 항목 | 값 |
|---|---|
| 체력 (Health) | 5 |
| 공격력 | 즉사 |
| 공격 간격 | — |
| 이동속도 (m/s) | 아기 2.5~6.25 · 성체 6 |
| 파워 (Power level) · 최대 | 2 · 1 |
| 섬광탄·잽건 | 통함 |
| [레이더 점](../ship/index.md#몬스터-점-크기) (지름 m) | 아기 0.39 · 성체 1.01 |
| 상태 번호 | 2 이상 = 공격 |

표 읽는 법은 [생명체](index.md#표-읽는-법)에 있습니다.

## 감지·추격

- **아기**: 시야 120° / 30m로 관찰만 합니다.
- **성체**: 대상을 쫓습니다.
- **놓침**: 실내 15m(외부 35m) 넘게 멀어지고 벽에 가리면 놓칩니다.

## 아기

아기는 **주워 들 수 있습니다.** 들고 다니면 함선까지 데려갈 수 있습니다.

### 자라는 조건

성장 수치가 **1**을 넘으면 성체로 변합니다. 수치는 **울고 있을 때만** 오릅니다.

| 상황 | 성체까지 우는 시간 (대략) |
|---|--:|
| 아직 아무도 안 들어 봄 | 약 220초 |
| 누군가 한 번이라도 들었음 | 약 17초 |
| 위 + 도망치는 중 | 약 12초 |
| 위 + 세게 흔들어 울린 뒤 계속 듦 | 약 6초 |

- 성장 속도 = 0.045(에셋 값) × 배율입니다.
    - 배율: 평소 1.3, 도망 1.8, 세게 흔듦 4. 아직 아무도 안 들어 봤으면 0.1배가 더 곱해집니다.
- **때리거나 죽이려 하면** 아기는 피해를 입지 않고, 놀라 도망치며 성장 수치가 **+0.6** 오릅니다.
    - 그래서 두 번 때리면 바로 성체가 됩니다.
- 0.8을 넘으면 곧 변할 거라는 표시를 보입니다.

### 울음

다음이면 웁니다.

- 놀람: 맞음, 큰 소리, 싫어하는 사람이 다가옴, 좋아하던 사람의 시체 (Body)를 봄
- 들고 있는 사람이 **피해를 입음**
- 뒤집힌 채 1.3초가 지남
- **시설 밖으로 데리고 나감.** 함선 안이 아니면 밖에서는 계속 웁니다.
- **우는 다른 맨이터 아기를 봄.** 울음이 옮습니다. 이렇게 우는 건 5초에 한 번까지입니다.

**달래기**: 든 채 좌클릭을 누르고 있으면 흔듭니다.

- 살살(한 번 누름): 약 1.4초면 그칩니다.
- 세게(0.25초 안에 두 번 누름): 약 2.5초 걸립니다.
- 울지 않을 때 **세게** 흔들면 1.25초 뒤 오히려 울며 도망칩니다.
- 시설 밖에서는 달래도 그치지 않습니다.
- 살살 흔들면 그 사람을 조금씩 더 좋아하게 됩니다.

### 폐기물 먹기

- 아기는 근처 **폐기물 (Scrap)을 지켜보다가 먹습니다.** 먹힌 폐기물은 **사라집니다.**
- 플레이어 시체와 다른 맨이터 아기는 먹지 않습니다.
- 확률: 볼 때마다 20%. **함선 안이면 70%**가 더해집니다.
- 한 번 먹으면 25초 쉽니다(1초 뒤부터는 40% 확률로 다시 먹음).
- 먹을수록 몸이 커 보이지만 능력치는 그대로입니다.

!!! warning "함선에 데려오면"
    함선 안에서는 폐기물을 먹을 확률이 훨씬 높습니다. 모아 둔 폐기물이 줄어듭니다.

## 성체

- 변신에 약 2.2초 걸립니다.
- 숨어서 다가오다(9m/s) 덮칩니다. 덮치는 속도 **17m/s**, 시설 밖이면 **25m/s**입니다.
    - 덮치는 거리: 벽 없이 **7m** 안(에셋 `attackDistance`, 시설 밖이면 23m), 또는 벽과 상관없이 4.5m 안
    - 덮치는 중 2.5초 동안 노릴 사람이 없으면 다시 숨어 다가옵니다.
- **숨어 다가오기**: 대상 가까운 노드로 돌아서 옵니다.
    - 대상이 동굴 숨는 곳에서 (탐색 범위 + 15m) 안이면 다가오기 시작하고, (탐색 범위 + 30m)를 넘으면 그만둡니다.
- **가짜 아기 울음**: 다가오는 동안 35% 확률로 아기 울음을 흉내 냅니다(4.2~7초 간격).
    - 대상이 정면 90° / 20m 안에서 보면 멈추고 18초 쉽니다(30%는 대신 턱을 딸깍거림).
    - 나머지 65%는 9초 동안 턱을 딸깍거립니다.
- 덮칠 때 닿으면 **즉사**합니다.
- 실내에서는 동굴 속 숨는 곳을 기준으로 돌아다니고, 너무 멀어지면 포기합니다.
- 안개 (Foggy) 날씨에는 시설 밖 시야가 짧아집니다.
- 성체는 체력 5이고, 무기와 상관없이 **한 대에 1씩** 줄어듭니다. 변신·특수 동작 중에는 안 맞습니다.
- 아기일 때는 죽일 수 없습니다.

## 여러 명일 때

- 성체는 시야와 상관없이 **가장 가까운 사람**을 쫓습니다. 다른 사람이 4m 넘게 더 가까워야 바뀝니다.
- 대상이 바뀌면 AI 소유권이 그 사람 컴퓨터로 넘어갑니다.

## 등장 확률

- **하루 동안**: 그날 한 마리 이상 나올 확률입니다. 마감 첫날(D-3) ~ 마감날(D-0) 범위이며, 마감이 가까울수록 높습니다.
- **한 번 뽑을 때**: 실내 몬스터를 한 마리 뽑을 때 이 몬스터가 나올 확률입니다. (희귀도 × [시간 곡선](#시간대)) 시각에 따라 달라지면 범위로 적었습니다.
- 몬스터를 죽이지 않았다고 보고 계산했습니다. 계산 방법은 [시간대별 기대 스폰](../moons/forecast.md#계산-방법)에 있습니다.
- 표에 없는 위성에는 나오지 않습니다.

| 위성 | 하루 동안 | 하루 동안 (일식) | 한 번 뽑을 때 | 희귀도 |
|---|--:|--:|--:|--:|
| [보우](../moons/vow.md) | 52 ~ 54% | 55 ~ 56% | 15 ~ 16% | 53 |
| [마치](../moons/march.md) | 23 ~ 24% | 24% | 3% | 9 |
| [오펜스](../moons/offense.md) | 22 ~ 23% | 22% | 3% | 7 |
| [어슈어런스](../moons/assurance.md) | 17% | 18% | 4% | 15 |
| [다인](../moons/dine.md) | 13% | 14% | 2% | 2 |
| [애더먼스](../moons/adamance.md) | 12 ~ 13% | 13 ~ 14% | 1% | 5 |
| [아터피스](../moons/artifice.md) | 9 ~ 10% | 9 ~ 10% | 1% | 14 |

### 시각별로 이미 나왔을 확률

그 시각의 스폰 배치까지 한 마리 이상 나왔을 확률입니다. 색이 진할수록 높습니다. (일식 아님, 마감 첫날(D-3) 기준)

| 위성 | 06시 | 08시 | 10시 | 12시 | 14시 | 16시 | 18시 | 20시 | 22시 |
|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| [보우](../moons/vow.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.17">3%</span> | <span class="lc-heat" style="--p:0.35">12%</span> | <span class="lc-heat" style="--p:0.52">27%</span> | <span class="lc-heat" style="--p:0.69">48%</span> | <span class="lc-heat" style="--p:0.72">52%</span> | <span class="lc-heat" style="--p:0.72">52%</span> | <span class="lc-heat" style="--p:0.72">52%</span> |
| [마치](../moons/march.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.03">1% 미만</span> | <span class="lc-heat" style="--p:0.10">1%</span> | <span class="lc-heat" style="--p:0.17">3%</span> | <span class="lc-heat" style="--p:0.28">8%</span> | <span class="lc-heat" style="--p:0.40">16%</span> | <span class="lc-heat" style="--p:0.47">22%</span> | <span class="lc-heat" style="--p:0.48">24%</span> | <span class="lc-heat" style="--p:0.49">24%</span> |
| [오펜스](../moons/offense.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.08">1%</span> | <span class="lc-heat" style="--p:0.22">5%</span> | <span class="lc-heat" style="--p:0.37">13%</span> | <span class="lc-heat" style="--p:0.45">20%</span> | <span class="lc-heat" style="--p:0.47">22%</span> | <span class="lc-heat" style="--p:0.48">23%</span> | <span class="lc-heat" style="--p:0.48">23%</span> |
| [어슈어런스](../moons/assurance.md) | <span class="lc-heat" style="--p:0.13">2%</span> | <span class="lc-heat" style="--p:0.18">3%</span> | <span class="lc-heat" style="--p:0.25">6%</span> | <span class="lc-heat" style="--p:0.31">10%</span> | <span class="lc-heat" style="--p:0.35">13%</span> | <span class="lc-heat" style="--p:0.39">15%</span> | <span class="lc-heat" style="--p:0.40">16%</span> | <span class="lc-heat" style="--p:0.41">16%</span> | <span class="lc-heat" style="--p:0.41">17%</span> |
| [다인](../moons/dine.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.10">1%</span> | <span class="lc-heat" style="--p:0.13">2%</span> | <span class="lc-heat" style="--p:0.16">3%</span> | <span class="lc-heat" style="--p:0.23">5%</span> | <span class="lc-heat" style="--p:0.32">10%</span> | <span class="lc-heat" style="--p:0.35">13%</span> | <span class="lc-heat" style="--p:0.36">13%</span> | <span class="lc-heat" style="--p:0.36">13%</span> |
| [애더먼스](../moons/adamance.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.03">1% 미만</span> | <span class="lc-heat" style="--p:0.06">1% 미만</span> | <span class="lc-heat" style="--p:0.13">2%</span> | <span class="lc-heat" style="--p:0.34">12%</span> | <span class="lc-heat" style="--p:0.35">12%</span> |
| [아터피스](../moons/artifice.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.04">1% 미만</span> | <span class="lc-heat" style="--p:0.08">1%</span> | <span class="lc-heat" style="--p:0.12">1%</span> | <span class="lc-heat" style="--p:0.19">4%</span> | <span class="lc-heat" style="--p:0.24">6%</span> | <span class="lc-heat" style="--p:0.27">7%</span> | <span class="lc-heat" style="--p:0.29">9%</span> |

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
