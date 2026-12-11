# 썸퍼 (Thumper)

**Thumper** · 실내 몬스터

보이면 쫓아오고, 직선에서 점점 빨라집니다.

## 능력치

| 항목 | 값 |
|---|---|
| 체력 (Health) | 4 |
| 공격력 | 40 |
| 공격 간격 | 0.65초 |
| 이동속도 (m/s) | −3~16 (직선 가속) |
| 파워 (Power level) · 최대 | 3 · 4 |
| 섬광탄·잽건 | 통함 |
| [레이더 점](../ship/index.md#몬스터-점-크기) (지름 m) | 1.37 |
| 상태 번호 | 1 추격 |

표 읽는 법은 [생명체](index.md#표-읽는-법)에 있습니다.

## 감지·추격

- **감지**: 시야 55° / 60m 안에 약 0.2초 보이면 추격합니다.
- 돌아다니는 중 섬광탄·잽건으로 기절시키면 기절시킨 사람을 바로 알아챕니다.
- **추격 중**: 시야가 65° / 80m로 넓어집니다.
- **끝**: 놓친 지 약 2초 뒤 마지막으로 본 곳 주변을 찾기 시작하고, 그 뒤 약 17초 동안 아무도 못 보면(놓친 때부터 약 20초) 포기합니다. 찾는 중에 시야(55° / 60m)에 누가 보이면 다시 추격합니다.

## 속도

- 돌아다닐 때 8m/s.
- 추격 중에는 **초당 +5m/s씩 빨라져** 최대 **16m/s**까지 갑니다. 곧은 복도에서 가장 위험합니다.
- **벽에 부딪히면** 속도가 1/5로 떨어집니다. 모퉁이를 자주 꺾으면 따라오기 어렵습니다.
- 사람을 물거나 맞으면 속도가 0 아래(뒤로 밀림)로 떨어졌다가 다시 오릅니다. 맞은 뒤 1초 동안은 더 빨리 회복합니다(+4.25).

## 공격

- 닿으면 **피해 40**, 0.65초마다.
- 죽인 사람의 **시체 (Body)를 물고 2.75초 동안 먹습니다**. 시체 3.3m 안에 오면 먹기 시작합니다(먹기 직전에 6.7m 안인지 한 번 더 확인. 함선 안 시체나 들고 있는 시체는 빼고). 그동안 그 시체는 다시 주울 수 없습니다.
- 15m 안에서 울부짖으면 공포가 오릅니다.

## 내는 소리

눈 없는 개가 들으면 이 몬스터 쪽으로 갑니다.

!!! note "실제로는 개가 듣지 못합니다"
    썸퍼는 시설 밖으로 나갈 수 없고, 눈 없는 개는 시설 안에 들어오지 못합니다. 소리는 **소리 난 자리 둘레의 범위 안**에 있는 몬스터에게만 가고, 시설 안은 바깥과 멀리 떨어진 곳(지하)에 있습니다. 그래서 **평소 게임에서는 개가 이 소리를 들을 일이 없습니다.** 아래 값은 코드에 들어 있는 소리 이벤트 값입니다.

    이 소리를 실제로 듣는 건 시설 안의 다른 몬스터입니다. ([소리를 듣는 다른 몬스터](noise.md#소리를-듣는-다른-몬스터): 비축 벌레, 집사, 가면 쓴 사람, 맨이터 아기, 포자 도마뱀, 시체꽃 등)

| 소리 | 범위 | 크기 | 개가 바로 분노 |
|---|--:|--:|--:|
| 벽 충돌 | 8m | 0.75 | 8m 전부 |

## 썸퍼를 때리면

- 무기 피해만큼 체력이 줄고, 잠깐 멈췄다가 다시 가속합니다.

## 물리면

피해 40이라 체력 100에서 100 → 60 → 20 → **5**(버팀, 중상) → 다음 한 대에 죽습니다. ([플레이어](../player/index.md))

## 여러 명일 때

- 시야 안에 여러 명이 있으면 **플레이어 번호가 앞선 사람**을 고릅니다. 가까운 순이 아닙니다. ([번호 순 판정](detection.md#여러-명일-때))
    - 그래서 번호가 뒤인 사람은 앞번호 사람과 같이 보이는 동안 알아채는 판정(0.2초)이 쌓이지 않습니다.
- 추격 중에도 약 0.075초마다 다시 보고, **보이는 사람 중 번호가 가장 앞선 사람**으로 대상을 바꿉니다. 쫓기던 사람이 앞번호 동료 근처로 가면 썸퍼가 그 동료에게 넘어갈 수 있습니다.
- 추격 중 **1.5m 안**에 벽 없이 들어온 사람이 있으면 번호와 상관없이 그 사람으로 대상을 바꿉니다.
- 물기는 대상이 아니어도 닿은 사람 누구에게나 합니다.
- 시체는 **지금 대상**의 시체만 먹습니다.

## 등장 확률

- **하루 동안**: 그날 한 마리 이상 나올 확률입니다. 마감 첫날(D-3) ~ 마감날(D-0) 범위이며, 마감이 가까울수록 높습니다.
- **한 번 뽑을 때**: 실내 몬스터를 한 마리 뽑을 때 이 몬스터가 나올 확률입니다. (희귀도 × [시간 곡선](#시간대)) 시각에 따라 달라지면 범위로 적었습니다.
- 몬스터를 죽이지 않았다고 보고 계산했습니다. 계산 방법은 [시간대별 기대 스폰](../moons/forecast.md#계산-방법)에 있습니다.
- 표에 없는 위성에는 나오지 않습니다.

| 위성 | 하루 동안 | 하루 동안 (일식) | 한 번 뽑을 때 | 희귀도 |
|---|--:|--:|--:|--:|
| [오펜스](../moons/offense.md) | 93% | 92 ~ 93% | 22% | 54 |
| [마치](../moons/march.md) | 92% | 93% | 18 ~ 19% | 66 |
| [타이탄](../moons/titan.md) | 74% | 75% | 9% | 54 |
| [애더먼스](../moons/adamance.md) | 51 ~ 52% | 53 ~ 54% | 5 ~ 6% | 27 |
| [엠브리온](../moons/embrion.md) | 44 ~ 46% | 44 ~ 45% | 9 ~ 10% | 30 |
| [아터피스](../moons/artifice.md) | 45 ~ 48% | 49 ~ 50% | 8% | 92 |
| [어슈어런스](../moons/assurance.md) | 21 ~ 22% | 21 ~ 22% | 7% | 24 |
| [다인](../moons/dine.md) | 13 ~ 14% | 12% | 2% | 3 |
| [익스페리멘테이션](../moons/experimentation.md) | 11 ~ 12% | 11% | 7% | 16 |
| [보우](../moons/vow.md) | 8% | 9 ~ 10% | 2% | 9 |

### 시각별로 이미 나왔을 확률

그 시각의 스폰 배치까지 한 마리 이상 나왔을 확률입니다. 색이 진할수록 높습니다. (일식 아님, 마감 첫날(D-3) 기준)

| 위성 | 06시 | 08시 | 10시 | 12시 | 14시 | 16시 | 18시 | 20시 | 22시 |
|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| [오펜스](../moons/offense.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.24">6%</span> | <span class="lc-heat" style="--p:0.54">30%</span> | <span class="lc-heat" style="--p:0.79">63%</span> | <span class="lc-heat" style="--p:0.93">87%</span> | <span class="lc-heat" style="--p:0.96">93%</span> | <span class="lc-heat" style="--p:0.96">93%</span> | <span class="lc-heat" style="--p:0.96">93%</span> |
| [마치](../moons/march.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.10">1%</span> | <span class="lc-heat" style="--p:0.26">7%</span> | <span class="lc-heat" style="--p:0.45">20%</span> | <span class="lc-heat" style="--p:0.66">43%</span> | <span class="lc-heat" style="--p:0.84">70%</span> | <span class="lc-heat" style="--p:0.94">88%</span> | <span class="lc-heat" style="--p:0.96">92%</span> | <span class="lc-heat" style="--p:0.96">92%</span> |
| [타이탄](../moons/titan.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.24">6%</span> | <span class="lc-heat" style="--p:0.44">20%</span> | <span class="lc-heat" style="--p:0.63">40%</span> | <span class="lc-heat" style="--p:0.79">62%</span> | <span class="lc-heat" style="--p:0.85">73%</span> | <span class="lc-heat" style="--p:0.86">74%</span> | <span class="lc-heat" style="--p:0.86">74%</span> | <span class="lc-heat" style="--p:0.86">74%</span> |
| [애더먼스](../moons/adamance.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.08">1%</span> | <span class="lc-heat" style="--p:0.16">3%</span> | <span class="lc-heat" style="--p:0.33">11%</span> | <span class="lc-heat" style="--p:0.70">50%</span> | <span class="lc-heat" style="--p:0.72">51%</span> |
| [엠브리온](../moons/embrion.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.11">1%</span> | <span class="lc-heat" style="--p:0.42">17%</span> | <span class="lc-heat" style="--p:0.54">30%</span> | <span class="lc-heat" style="--p:0.59">34%</span> | <span class="lc-heat" style="--p:0.63">40%</span> | <span class="lc-heat" style="--p:0.67">45%</span> | <span class="lc-heat" style="--p:0.68">46%</span> | <span class="lc-heat" style="--p:0.68">46%</span> |
| [아터피스](../moons/artifice.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.10">1%</span> | <span class="lc-heat" style="--p:0.21">4%</span> | <span class="lc-heat" style="--p:0.31">10%</span> | <span class="lc-heat" style="--p:0.44">19%</span> | <span class="lc-heat" style="--p:0.55">31%</span> | <span class="lc-heat" style="--p:0.63">39%</span> | <span class="lc-heat" style="--p:0.67">45%</span> |
| [어슈어런스](../moons/assurance.md) | <span class="lc-heat" style="--p:0.17">3%</span> | <span class="lc-heat" style="--p:0.24">6%</span> | <span class="lc-heat" style="--p:0.32">10%</span> | <span class="lc-heat" style="--p:0.38">14%</span> | <span class="lc-heat" style="--p:0.42">18%</span> | <span class="lc-heat" style="--p:0.45">20%</span> | <span class="lc-heat" style="--p:0.46">21%</span> | <span class="lc-heat" style="--p:0.47">22%</span> | <span class="lc-heat" style="--p:0.47">22%</span> |
| [다인](../moons/dine.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.10">1%</span> | <span class="lc-heat" style="--p:0.13">2%</span> | <span class="lc-heat" style="--p:0.17">3%</span> | <span class="lc-heat" style="--p:0.23">5%</span> | <span class="lc-heat" style="--p:0.34">12%</span> | <span class="lc-heat" style="--p:0.38">14%</span> | <span class="lc-heat" style="--p:0.38">14%</span> | <span class="lc-heat" style="--p:0.38">14%</span> |
| [익스페리멘테이션](../moons/experimentation.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.09">1%</span> | <span class="lc-heat" style="--p:0.20">4%</span> | <span class="lc-heat" style="--p:0.29">8%</span> | <span class="lc-heat" style="--p:0.34">11%</span> | <span class="lc-heat" style="--p:0.34">12%</span> | <span class="lc-heat" style="--p:0.34">12%</span> | <span class="lc-heat" style="--p:0.34">12%</span> | <span class="lc-heat" style="--p:0.34">12%</span> |
| [보우](../moons/vow.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.05">1% 미만</span> | <span class="lc-heat" style="--p:0.14">2%</span> | <span class="lc-heat" style="--p:0.21">4%</span> | <span class="lc-heat" style="--p:0.28">8%</span> | <span class="lc-heat" style="--p:0.28">8%</span> | <span class="lc-heat" style="--p:0.28">8%</span> | <span class="lc-heat" style="--p:0.28">8%</span> |

시각은 스폰 배치의 곡선 시각이라 실제로 나오는 시각과 조금 다릅니다. ([그래프 읽는 법](../moons/forecast.md#그래프-읽는-법))

## 시간대

그 시각에 희귀도가 몇 %로 적용되는지입니다. (100% = 그대로, 0% = 안 나옴) 자세한 설명은 [생명체](index.md#시간대)에 있습니다.

하루 내내 거의 그대로입니다. 가장 낮을 때도 **97%**(06시)입니다.

<svg class="lc-curve" viewBox="0 0 560 210" role="img" aria-label="시간 곡선: 6시 97%, 8시 98%, 10시 99%, 12시 99%, 14시 99%, 16시 100%, 18시 100%, 20시 100%, 22시 100%"><line class="lc-curve__grid" x1="46" x2="544" y1="176.0" y2="176.0"/><text class="lc-curve__tick" x="40" y="180.0" text-anchor="end">0%</text><line class="lc-curve__grid" x1="46" x2="544" y1="95.0" y2="95.0"/><text class="lc-curve__tick" x="40" y="99.0" text-anchor="end">50%</text><line class="lc-curve__base" x1="46" x2="544" y1="14.0" y2="14.0"/><text class="lc-curve__tick" x="40" y="18.0" text-anchor="end">100%</text><text class="lc-curve__tick" x="46.0" y="198" text-anchor="middle">06시</text><text class="lc-curve__tick" x="108.2" y="198" text-anchor="middle">08시</text><text class="lc-curve__tick" x="170.5" y="198" text-anchor="middle">10시</text><text class="lc-curve__tick" x="232.8" y="198" text-anchor="middle">12시</text><text class="lc-curve__tick" x="295.0" y="198" text-anchor="middle">14시</text><text class="lc-curve__tick" x="357.2" y="198" text-anchor="middle">16시</text><text class="lc-curve__tick" x="419.5" y="198" text-anchor="middle">18시</text><text class="lc-curve__tick" x="481.8" y="198" text-anchor="middle">20시</text><text class="lc-curve__tick" x="544.0" y="198" text-anchor="middle">22시</text><polyline class="lc-curve__line" points="46.0,18.9 108.2,17.2 170.5,15.6 232.8,15.6 295.0,15.6 357.2,14.0 419.5,14.0 481.8,14.0 544.0,14.0"/><g class="lc-curve__pt"><title>06시: 97%</title><circle class="lc-curve__hit" cx="46.0" cy="18.9" r="11"/><circle class="lc-curve__dot" cx="46.0" cy="18.9" r="4"/></g><g class="lc-curve__pt"><title>08시: 98%</title><circle class="lc-curve__hit" cx="108.2" cy="17.2" r="11"/><circle class="lc-curve__dot" cx="108.2" cy="17.2" r="4"/></g><g class="lc-curve__pt"><title>10시: 99%</title><circle class="lc-curve__hit" cx="170.5" cy="15.6" r="11"/><circle class="lc-curve__dot" cx="170.5" cy="15.6" r="4"/></g><g class="lc-curve__pt"><title>12시: 99%</title><circle class="lc-curve__hit" cx="232.8" cy="15.6" r="11"/><circle class="lc-curve__dot" cx="232.8" cy="15.6" r="4"/></g><g class="lc-curve__pt"><title>14시: 99%</title><circle class="lc-curve__hit" cx="295.0" cy="15.6" r="11"/><circle class="lc-curve__dot" cx="295.0" cy="15.6" r="4"/></g><g class="lc-curve__pt"><title>16시: 100%</title><circle class="lc-curve__hit" cx="357.2" cy="14.0" r="11"/><circle class="lc-curve__dot" cx="357.2" cy="14.0" r="4"/></g><g class="lc-curve__pt"><title>18시: 100%</title><circle class="lc-curve__hit" cx="419.5" cy="14.0" r="11"/><circle class="lc-curve__dot" cx="419.5" cy="14.0" r="4"/></g><g class="lc-curve__pt"><title>20시: 100%</title><circle class="lc-curve__hit" cx="481.8" cy="14.0" r="11"/><circle class="lc-curve__dot" cx="481.8" cy="14.0" r="4"/></g><g class="lc-curve__pt"><title>22시: 100%</title><circle class="lc-curve__hit" cx="544.0" cy="14.0" r="11"/><circle class="lc-curve__dot" cx="544.0" cy="14.0" r="4"/></g></svg>

??? note "시각별 값"

    | 06시 | 08시 | 10시 | 12시 | 14시 | 16시 | 18시 | 20시 | 22시 |
    |--:|--:|--:|--:|--:|--:|--:|--:|--:|
    | 97% | 98% | 99% | 99% | 99% | 100% | 100% | 100% | 100% |

## 관련 문서

- [생명체 전체 비교](index.md)
- [감지·추격](detection.md)
- [체력·공격·상태](combat.md)
