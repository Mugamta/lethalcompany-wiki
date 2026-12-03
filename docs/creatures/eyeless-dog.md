# 눈 없는 개 (Eyeless Dog)

**Eyeless Dog** · 외부 몬스터

소리만 듣습니다. 가까이서 소리를 내면 바로 분노해 달려옵니다.

## 능력치

| 항목 | 값 |
|---|---|
| 체력 | 12 |
| 공격력 | 즉사 |
| 공격 간격 | — |
| 이동속도 (m/s) | 3.5 · 의심 4.5 · 추격 13~18 |
| 파워 · 최대 | 2 · 8 |
| 섬광탄·잽건 | 통함 |
| [레이더 점](../ship/index.md#몬스터-점-크기) (지름 m) | 2.08 |
| 상태 번호 | 2 이상 = 공격 |

표 읽는 법은 [생명체](index.md#표-읽는-법)에 있습니다.

## 감지·추격

- **소리로만** 감지합니다.
- 소리 크기 × 18m 안에서 나면 바로 분노합니다. 그 밖이면 의심이 1씩 쌓입니다.
    - 의심 5 → 조사하러 옴
    - 의심 9 → 분노
- 벽 너머 소리는 크기와 분노 거리가 절반이 됩니다.

| 발소리 | 들리는 범위 | 바로 분노 | 벽 너머 |
|---|--:|--:|---|
| 걷기 | 17m | 7.2m | 무시 |
| 달리기 | 22m | 10.8m | 5.4m |

## 공격

- 달려드는 중(상태 3)에 닿으면 **즉사**합니다.
- **판정은 입이 아니라 몸 전체**를 감싸는 캡슐 하나입니다. 발밑에서 뒤 1m ~ 앞 4.8m, 폭 2.4m, 높이 2.3m로 이빨 바로 앞까지 덮습니다. ([판정 크기](combat.md#몬스터별-판정-크기))
- **분노하지 않은 개도 스치면 죽습니다.** 닿을 때마다 한 단계씩 넘어가는데, 겹쳐 있는 동안 물리 프레임마다 검사하기 때문입니다.
    1. 평소·의심 중(0·1)에 닿음 → 그 사람을 쫓기 시작(2)
    2. 다음 프레임에도 닿아 있음 → 그 자리에서 바로 달려듦(3)
    3. 그다음 프레임에도 닿아 있음 → 즉사
    - 그래서 분노 울음소리 없이 바로 물립니다. 판정에서 빠져나갈 틈이 사실상 없습니다.
- **벽 검사**: 개 위치 1m 위에서 내 시점(카메라)까지 선을 그어 벽·지형에 막히면 공격하지 않습니다.
- **문 닫힌 함선**: 개와 플레이어 중 한쪽만 함선 안이면 닿아도 공격하지 않습니다.
    - 이 검사는 **문이 닫혀 있을 때만** 합니다. 문이 열려 있으면 벽 검사만 남습니다.
    - 판정이 앞으로 4.8m나 나와 있어서, 문이 열려 있으면 함선 안 문 근처에 있어도 물릴 수 있습니다.
- **크루저**: 적재함 뒷문이 닫혀 있으면 차에 탄 사람을 공격하지 못합니다. 운전석·조수석에 앉은 사람은 3m 안까지 오면 공격합니다.
- 물어 죽이는 동작 중에 맞으면 동작을 멈춥니다. 다만 플레이어는 동작이 시작될 때 이미 죽습니다.
- 플레이어에게 맞으면 바로 분노해 그 사람에게 달려듭니다.

## 다른 몬스터

- 다른 종류의 몬스터와 닿으면 **피해 2**를 줍니다(1초마다). 분노 중이면 그 몬스터에게 달려듭니다.
- 다른 몬스터가 매기는 위협도는 5(체력 1이면 3), 추격 중 +3입니다. ([위협](detection.md#위협도와-가시성))

## 여러 명일 때

- 개는 사람을 대상으로 고르지 않습니다. **소리 난 곳**으로 갑니다.
- 분노 중에도 새 소리를 들으면 **가장 최근 소리** 쪽으로 방향을 바꿉니다. 여러 명이 소리를 내면 이리저리 오갑니다.
- 소리를 낸 사람의 컴퓨터가 개를 맡습니다(소유권). 발소리는 그 사람 컴퓨터에서만 소리 이벤트가 됩니다. ([개가 향하는 지점은 공유되지 않음](noise.md#개가-향하는-지점은-공유되지-않음))
- 분노해서 울부짖으면 **맵에 있는 다른 개가 모두** 그 자리로 와서 분노합니다. 거리 제한이 없습니다.
- 달려드는 중에 닿은 사람은 소리를 낸 사람이 아니어도 죽습니다.

## 개가 무시하는 소리

- 크기 0.25 미만
- 같은 자리에서 15회 넘게 반복된 소리 (붐박스는 켠 지 15초 뒤부터)
- 다른 사람 발소리의 사본 (noiseID 7)
- 몬스터 애니메이션 소리, 거대 딱따구리 발소리
- 개가 기절했거나 먹는 중
- 직전 소리 후 0.03초 안

아이템·시설 소리별 범위는 [소리와 눈 없는 개](noise.md)에 모두 있습니다.

## 함선 지붕

지붕 위 사람은 "함선 바닥 위"지만 "함선 안"은 아닙니다. 지붕은 걸어서 갈 수 없는 내비메시 섬이라 걸어 다니는 몬스터는 못 올라옵니다. ([함선 지붕](../ship/index.md#함선-지붕))

- 지붕에서 낸 소리는 **줄지 않고 그대로** 들립니다. 소리가 줄어드는 건 문 닫힌 함선 **안**뿐입니다.
- 문이 닫혀 있어도 지붕 위 사람은 "함선 안"이 아니라 공격 대상입니다.
- 하지만 올라오지 못하고, 판정 높이가 약 2.3m라 땅에서 닿지 않습니다.

## 등장 확률

- **하루 동안**: 그날 한 마리 이상 나올 확률입니다. 마감 첫날(D-3) ~ 마감날(D-0) 범위이며, 마감이 가까울수록 높습니다.
- **한 번 뽑을 때**: 외부 몬스터를 한 마리 뽑을 때 이 몬스터가 나올 확률입니다. (희귀도 × [시간 곡선](#시간대)) 시각에 따라 달라지면 범위로 적었습니다.
- 몬스터를 죽이지 않았다고 보고 계산했습니다. 계산 방법은 [시간대별 기대 스폰](../moons/forecast.md#계산-방법)에 있습니다.
- 표에 없는 위성에는 나오지 않습니다.

| 위성 | 하루 동안 | 하루 동안 (일식) | 한 번 뽑을 때 | 희귀도 |
|---|--:|--:|--:|--:|
| [타이탄](../moons/titan.md) | 89 ~ 90% | 94 ~ 95% | 65 ~ 74% | 80 |
| [오펜스](../moons/offense.md) | 86 ~ 94% | 97% | 47 ~ 49% | 100 |
| [어슈어런스](../moons/assurance.md) | 80 ~ 91% | 92 ~ 93% | 40% | 78 |
| [마치](../moons/march.md) | 74 ~ 82% | 84% | 26 ~ 29% | 49 |
| [렌드](../moons/rend.md) | 73 ~ 79% | 86 ~ 87% | 55 ~ 63% | 74 |
| [아터피스](../moons/artifice.md) | 70 ~ 71% | 85% | 18 ~ 32% | 19 |
| [익스페리멘테이션](../moons/experimentation.md) | 62 ~ 76% | 100% | 56 ~ 57% | 75 |
| [애더먼스](../moons/adamance.md) | 60 ~ 68% | 88% | 20 ~ 22% | 19 |
| [엠브리온](../moons/embrion.md) | 43 ~ 50% | 75 ~ 76% | 2 ~ 7% | 3 |
| [다인](../moons/dine.md) | 38 ~ 40% | 47 ~ 48% | 14 ~ 19% | 19 |
| [보우](../moons/vow.md) | 3% | 4% | 1% | 3 |

### 시각별로 이미 나왔을 확률

그 시각의 스폰 배치까지 한 마리 이상 나왔을 확률입니다. 색이 진할수록 높습니다. (일식 아님, 마감 첫날(D-3) 기준)

| 위성 | 08시 | 10시 | 12시 | 14시 | 16시 | 18시 | 20시 | 22시 |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| [타이탄](../moons/titan.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.37">14%</span> | <span class="lc-heat" style="--p:0.64">40%</span> | <span class="lc-heat" style="--p:0.82">68%</span> | <span class="lc-heat" style="--p:0.92">85%</span> | <span class="lc-heat" style="--p:0.94">89%</span> |
| [오펜스](../moons/offense.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.31">10%</span> | <span class="lc-heat" style="--p:0.56">31%</span> | <span class="lc-heat" style="--p:0.69">48%</span> | <span class="lc-heat" style="--p:0.83">69%</span> | <span class="lc-heat" style="--p:0.93">86%</span> |
| [어슈어런스](../moons/assurance.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.27">8%</span> | <span class="lc-heat" style="--p:0.38">15%</span> | <span class="lc-heat" style="--p:0.47">22%</span> | <span class="lc-heat" style="--p:0.71">51%</span> | <span class="lc-heat" style="--p:0.89">80%</span> |
| [마치](../moons/march.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.23">5%</span> | <span class="lc-heat" style="--p:0.51">26%</span> | <span class="lc-heat" style="--p:0.75">56%</span> | <span class="lc-heat" style="--p:0.86">74%</span> |
| [렌드](../moons/rend.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.33">11%</span> | <span class="lc-heat" style="--p:0.46">21%</span> | <span class="lc-heat" style="--p:0.54">30%</span> | <span class="lc-heat" style="--p:0.69">47%</span> | <span class="lc-heat" style="--p:0.85">73%</span> |
| [아터피스](../moons/artifice.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.22">5%</span> | <span class="lc-heat" style="--p:0.52">27%</span> | <span class="lc-heat" style="--p:0.74">54%</span> | <span class="lc-heat" style="--p:0.82">68%</span> | <span class="lc-heat" style="--p:0.84">70%</span> | <span class="lc-heat" style="--p:0.84">70%</span> |
| [익스페리멘테이션](../moons/experimentation.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.31">10%</span> | <span class="lc-heat" style="--p:0.54">29%</span> | <span class="lc-heat" style="--p:0.79">62%</span> |
| [애더먼스](../moons/adamance.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.21">4%</span> | <span class="lc-heat" style="--p:0.39">16%</span> | <span class="lc-heat" style="--p:0.58">34%</span> | <span class="lc-heat" style="--p:0.77">60%</span> |
| [엠브리온](../moons/embrion.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.14">2%</span> | <span class="lc-heat" style="--p:0.35">12%</span> | <span class="lc-heat" style="--p:0.53">28%</span> | <span class="lc-heat" style="--p:0.64">41%</span> | <span class="lc-heat" style="--p:0.65">43%</span> |
| [다인](../moons/dine.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.16">3%</span> | <span class="lc-heat" style="--p:0.33">11%</span> | <span class="lc-heat" style="--p:0.53">28%</span> | <span class="lc-heat" style="--p:0.61">38%</span> |
| [보우](../moons/vow.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.05">1% 미만</span> | <span class="lc-heat" style="--p:0.10">1%</span> | <span class="lc-heat" style="--p:0.14">2%</span> | <span class="lc-heat" style="--p:0.16">3%</span> | <span class="lc-heat" style="--p:0.18">3%</span> |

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
- [소리와 눈 없는 개](noise.md)
