# 포자 도마뱀 (Spore Lizard)

**Spore Lizard** · 실내 몬스터

보이면 도망칩니다. 몰리면 반격하고, 몸에 닿으면 뭅니다.

## 능력치

| 항목 | 값 |
|---|---|
| 체력 (Health) | 불가 |
| 공격력 | 20 |
| 공격 간격 | 1초 |
| 이동속도 (m/s) | 4 · 도망 최대 12 |
| 파워 (Power level) · 최대 | 1 · 2 |
| 섬광탄·잽건 | 통함 |
| [레이더 점](../ship/index.md#몬스터-점-크기) (지름 m) | 1.51 |
| 상태 번호 | 2 공격/추격 |

표 읽는 법은 [생명체](index.md#표-읽는-법)에 있습니다.

## 감지·추격

- 시야 45° / 20m (2m 무관)에 보이면 **도망칩니다.** 쫓아오지 않습니다.
- 도망 중 가까이 오면 경고하다가 공격합니다.
    - 7m 안에 1초 있으면 발을 구릅니다.
    - 5m 안으로 오면 꼬리를 흔들어 포자를 뿜습니다.
    - 그 뒤에도 5m 안이면 공격합니다.
- 도망칠 곳이 없으면 멈춰서 1초 뒤 발 구르기, 3초 뒤 포자, 그다음 공격합니다.

## 공격·포자

- 물면 **피해 20**, 1초에 한 번.
- **몸에 닿으면 상태와 상관없이 뭅니다.** 돌아다니는 중에 부딪혀도 물고, 그 뒤 도망 상태로 바뀝니다.
- **공격 상태는 짧은 돌진입니다.** 9m/s로 시작해 초당 5씩 느려지고, 약 2초 뒤 다시 도망 상태로 돌아갑니다.
    - 물면 속도가 0.25로 떨어집니다.
- 때려도 반응하지 않습니다(맞았을 때 처리가 없음).
- 섬광탄·잽건으로 기절시키면 도망 상태가 됩니다. 공격 중이어도 도망으로 돌아갑니다.
- 포자는 **연기일 뿐 피해나 중독이 없습니다.** 시야만 가립니다.
- 도망칠 때는 점점 빨라져 최대 **12m/s**까지 갑니다. 평소에는 4m/s.
    - 알아챈 뒤 약 1.5초는 서 있다가 초당 4씩 빨라집니다. 포자를 뿜은 뒤에는 3m/s부터 다시 오릅니다.
- 15m 안의 소리를 들으면 그쪽을 봅니다(벽 너머 소리는 절반 크기로 계산).

## 내는 소리

| 소리 | 범위 | 크기 |
|---|--:|--:|
| 발 구르기 | 8m | 0.8 |

시설 안이라 눈 없는 개는 듣지 못합니다. 시설 안의 [소리를 듣는 다른 몬스터](noise.md#소리를-듣는-다른-몬스터)가 듣습니다.

## 여러 명일 때

- 처음 알아채는 판정은 보이는 사람 중 **번호가 앞선 사람**으로 합니다. ([번호 순 판정](detection.md#여러-명일-때))
- 도망치는 동안에는 보이는 사람 중 **가장 가까운 사람**에게서 멀어집니다. 더 가까운 사람이 보이면 그 사람 기준으로 바꿉니다.
- 발 구르기·포자 판정도 가장 가까운 사람의 거리로 합니다.
- 공격 상태가 되면 그때의 가장 가까운 사람만 쫓습니다.
- 5초 동안 아무도 안 보이면 다시 돌아다닙니다.

## 등장 확률

- **하루 동안**: 그날 한 마리 이상 나올 확률입니다. 마감 첫날(D-3) ~ 마감날(D-0) 범위이며, 마감이 가까울수록 높습니다.
- **한 번 뽑을 때**: 실내 몬스터를 한 마리 뽑을 때 이 몬스터가 나올 확률입니다. (희귀도 × [시간 곡선](#시간대)) 시각에 따라 달라지면 범위로 적었습니다.
- 몬스터를 죽이지 않았다고 보고 계산했습니다. 계산 방법은 [시간대별 기대 스폰](../moons/forecast.md#계산-방법)에 있습니다.
- 표에 없는 위성에는 나오지 않습니다.

| 위성 | 하루 동안 | 하루 동안 (일식) | 한 번 뽑을 때 | 희귀도 |
|---|--:|--:|--:|--:|
| [애더먼스](../moons/adamance.md) | 66% | 67 ~ 68% | 6 ~ 8% | 33 |
| [엠브리온](../moons/embrion.md) | 58 ~ 59% | 58 ~ 59% | 11 ~ 13% | 35 |
| [아터피스](../moons/artifice.md) | 49 ~ 52% | 52 ~ 54% | 7 ~ 8% | 90 |
| [익스페리멘테이션](../moons/experimentation.md) | 39 ~ 40% | 41% | 12 ~ 13% | 28 |
| [타이탄](../moons/titan.md) | 34 ~ 35% | 34 ~ 35% | 3% | 16 |
| [보우](../moons/vow.md) | 28 ~ 29% | 30% | 5 ~ 6% | 19 |
| [마치](../moons/march.md) | 26% | 28% | 3% | 9 |
| [오펜스](../moons/offense.md) | 24 ~ 25% | 25 ~ 26% | 3% | 7 |
| [다인](../moons/dine.md) | 22 ~ 23% | 22 ~ 23% | 3 ~ 4% | 3 |
| [어슈어런스](../moons/assurance.md) | 20 ~ 21% | 19 ~ 21% | 4% | 14 |
| [렌드](../moons/rend.md) | 13 ~ 14% | 13 ~ 14% | 2% | 7 |

### 시각별로 이미 나왔을 확률

그 시각의 스폰 배치까지 한 마리 이상 나왔을 확률입니다. 색이 진할수록 높습니다. (일식 아님, 마감 첫날(D-3) 기준)

| 위성 | 06시 | 08시 | 10시 | 12시 | 14시 | 16시 | 18시 | 20시 | 22시 |
|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| [애더먼스](../moons/adamance.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.08">1%</span> | <span class="lc-heat" style="--p:0.17">3%</span> | <span class="lc-heat" style="--p:0.37">14%</span> | <span class="lc-heat" style="--p:0.79">63%</span> | <span class="lc-heat" style="--p:0.81">66%</span> |
| [엠브리온](../moons/embrion.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.10">1%</span> | <span class="lc-heat" style="--p:0.45">20%</span> | <span class="lc-heat" style="--p:0.59">35%</span> | <span class="lc-heat" style="--p:0.64">42%</span> | <span class="lc-heat" style="--p:0.70">49%</span> | <span class="lc-heat" style="--p:0.76">57%</span> | <span class="lc-heat" style="--p:0.77">59%</span> | <span class="lc-heat" style="--p:0.77">59%</span> |
| [아터피스](../moons/artifice.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.11">1%</span> | <span class="lc-heat" style="--p:0.20">4%</span> | <span class="lc-heat" style="--p:0.30">9%</span> | <span class="lc-heat" style="--p:0.43">19%</span> | <span class="lc-heat" style="--p:0.56">31%</span> | <span class="lc-heat" style="--p:0.64">42%</span> | <span class="lc-heat" style="--p:0.70">49%</span> |
| [익스페리멘테이션](../moons/experimentation.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.14">2%</span> | <span class="lc-heat" style="--p:0.31">9%</span> | <span class="lc-heat" style="--p:0.48">23%</span> | <span class="lc-heat" style="--p:0.59">35%</span> | <span class="lc-heat" style="--p:0.62">38%</span> | <span class="lc-heat" style="--p:0.62">39%</span> | <span class="lc-heat" style="--p:0.62">39%</span> | <span class="lc-heat" style="--p:0.62">39%</span> |
| [타이탄](../moons/titan.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.13">2%</span> | <span class="lc-heat" style="--p:0.26">7%</span> | <span class="lc-heat" style="--p:0.38">14%</span> | <span class="lc-heat" style="--p:0.50">25%</span> | <span class="lc-heat" style="--p:0.57">33%</span> | <span class="lc-heat" style="--p:0.58">34%</span> | <span class="lc-heat" style="--p:0.58">34%</span> | <span class="lc-heat" style="--p:0.58">34%</span> |
| [보우](../moons/vow.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.08">1%</span> | <span class="lc-heat" style="--p:0.22">5%</span> | <span class="lc-heat" style="--p:0.34">12%</span> | <span class="lc-heat" style="--p:0.50">25%</span> | <span class="lc-heat" style="--p:0.53">29%</span> | <span class="lc-heat" style="--p:0.54">29%</span> | <span class="lc-heat" style="--p:0.54">29%</span> |
| [마치](../moons/march.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.04">1% 미만</span> | <span class="lc-heat" style="--p:0.10">1%</span> | <span class="lc-heat" style="--p:0.19">4%</span> | <span class="lc-heat" style="--p:0.28">8%</span> | <span class="lc-heat" style="--p:0.40">16%</span> | <span class="lc-heat" style="--p:0.48">23%</span> | <span class="lc-heat" style="--p:0.51">26%</span> | <span class="lc-heat" style="--p:0.51">26%</span> |
| [오펜스](../moons/offense.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.09">1%</span> | <span class="lc-heat" style="--p:0.22">5%</span> | <span class="lc-heat" style="--p:0.35">12%</span> | <span class="lc-heat" style="--p:0.46">21%</span> | <span class="lc-heat" style="--p:0.49">24%</span> | <span class="lc-heat" style="--p:0.49">24%</span> | <span class="lc-heat" style="--p:0.49">24%</span> |
| [다인](../moons/dine.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.13">2%</span> | <span class="lc-heat" style="--p:0.16">3%</span> | <span class="lc-heat" style="--p:0.20">4%</span> | <span class="lc-heat" style="--p:0.29">9%</span> | <span class="lc-heat" style="--p:0.42">18%</span> | <span class="lc-heat" style="--p:0.48">23%</span> | <span class="lc-heat" style="--p:0.48">23%</span> | <span class="lc-heat" style="--p:0.48">23%</span> |
| [어슈어런스](../moons/assurance.md) | <span class="lc-heat" style="--p:0.13">2%</span> | <span class="lc-heat" style="--p:0.20">4%</span> | <span class="lc-heat" style="--p:0.27">7%</span> | <span class="lc-heat" style="--p:0.34">12%</span> | <span class="lc-heat" style="--p:0.39">15%</span> | <span class="lc-heat" style="--p:0.42">18%</span> | <span class="lc-heat" style="--p:0.44">20%</span> | <span class="lc-heat" style="--p:0.45">20%</span> | <span class="lc-heat" style="--p:0.45">21%</span> |
| [렌드](../moons/rend.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.04">1% 미만</span> | <span class="lc-heat" style="--p:0.10">1%</span> | <span class="lc-heat" style="--p:0.17">3%</span> | <span class="lc-heat" style="--p:0.23">5%</span> | <span class="lc-heat" style="--p:0.29">8%</span> | <span class="lc-heat" style="--p:0.33">11%</span> | <span class="lc-heat" style="--p:0.35">12%</span> | <span class="lc-heat" style="--p:0.35">13%</span> |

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
