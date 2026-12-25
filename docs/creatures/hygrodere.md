# 하이그로디어 (Hygrodere)

**Hygrodere** · 실내 몬스터

시야 감지 없이 가장 가까운 사람 쪽으로 천천히 움직입니다. 붐박스를 들으면 얌전해집니다.

## 능력치

| 항목 | 값 |
|---|---|
| 체력 (Health) | 3 |
| 공격력 | 35 |
| 공격 간격 | 0.25초 |
| 이동속도 (m/s) | 0.5 · 화남 0.6 · 얌전할 때 최대 3 |
| 파워 (Power level) · 최대 | 1 · 2 |
| 섬광탄·잽건 | 통함 |
| [레이더 점](../ship/index.md#몬스터-점-크기) (지름 m) | 2.25 |

표 읽는 법은 [생명체](index.md#표-읽는-법)에 있습니다.

## 감지·추격

- 시야 감지가 없습니다. 소리는 **붐박스**만 듣습니다.
    - 벽 없이 12m 안에서 붐박스가 울리면 2초 동안 얌전해집니다. 공격하지 않고 몸이 1.5m로 줄어듭니다.
    - 얌전한 동안에는 오히려 **빨라집니다.** 속도가 3까지 서서히 오릅니다.
    - 대상 **5m 앞에서 멈춥니다**(`stoppingDistance` 5). 그래서 붐박스를 든 사람을 따라다니는 모습이 됩니다.
- **속도**: 평소 0.5m/s, 화났을 때 0.6m/s, 얌전할 때 최대 3m/s.
- 거리 제한 없이 가장 가까운 플레이어 쪽으로 천천히 움직입니다.
- **몸이 닿는 범위**: 중심에서 최대 **3.5m**(프리팹 값 `slimeRange`, 코드 기본값 8)
    - 경사를 오를 때는 절반(최소 1.5m)
    - 맞으면 18초 동안 화가 나서 9.5m(3.5 + 6)까지 늘어납니다.
    - 기절하면 2m로 줄어듭니다.
    - 기절한 동안 화남 시간이 **7초**로 고정됩니다. 그래서 기절 (Stun)이 풀린 뒤 7초 동안 화가 나 9.5m까지 늘어납니다.

## 공격

- 몸에 닿아 있으면 **0.25초마다 피해 35**입니다. 체력 100이면 1초도 안 돼 죽습니다.
- 붐박스로 얌전해진 동안은 공격하지 않습니다. 단, 맞아서 화가 난 동안(18초)은 붐박스가 소용없습니다.
- 죽인 플레이어의 시체 (Body)를 2초 동안 몸속에 넣었다가 **빈 옷**만 남깁니다.
- 플레이어를 죽이면 화남 시간이 0으로 돌아갑니다.

## 여러 명일 때

- 거리 제한 없이 **가장 가까운 사람** 쪽으로 움직입니다. 다른 사람이 4m 넘게 더 가까워야 바뀝니다.
- 몸에 닿은 사람은 대상이 아니어도 피해를 입습니다.

## 등장 확률

- **하루 동안**: 그날 한 마리 이상 나올 확률입니다. 마감 첫날(D-3) ~ 마감날(D-0) 범위이며, 마감이 가까울수록 높습니다.
- **한 번 뽑을 때**: 실내 몬스터를 한 마리 뽑을 때 이 몬스터가 나올 확률입니다. (희귀도 × [시간 곡선](#시간대)) 시각에 따라 달라지면 범위로 적었습니다.
- 몬스터를 죽이지 않았다고 보고 계산했습니다. 계산 방법은 [시간대별 기대 스폰](../moons/forecast.md#계산-방법)에 있습니다.
- 표에 없는 위성에는 나오지 않습니다.

| 위성 | 하루 동안 | 하루 동안 (일식) | 한 번 뽑을 때 | 희귀도 |
|---|--:|--:|--:|--:|
| [오펜스](../moons/offense.md) | 76% | 75 ~ 76% | 14 ~ 15% | 35 |
| [애더먼스](../moons/adamance.md) | 67 ~ 68% | 70 ~ 71% | 11 ~ 12% | 36 |
| [엠브리온](../moons/embrion.md) | 65% | 63 ~ 64% | 13 ~ 15% | 42 |
| [다인](../moons/dine.md) | 45% | 46% | 7 ~ 8% | 7 |
| [익스페리멘테이션](../moons/experimentation.md) | 42 ~ 43% | 44% | 13 ~ 14% | 31 |
| [아터피스](../moons/artifice.md) | 40 ~ 44% | 44 ~ 47% | 6% | 73 |
| [마치](../moons/march.md) | 39 ~ 40% | 40 ~ 41% | 4% | 15 |
| [타이탄](../moons/titan.md) | 39 ~ 42% | 40 ~ 41% | 3 ~ 4% | 20 |
| [보우](../moons/vow.md) | 38 ~ 39% | 40% | 8% | 28 |
| [어슈어런스](../moons/assurance.md) | 36% | 36 ~ 37% | 8% | 28 |
| [렌드](../moons/rend.md) | 11% | 12% | 1 ~ 2% | 6 |

### 시각별로 이미 나왔을 확률

그 시각의 스폰 배치까지 한 마리 이상 나왔을 확률입니다. 색이 진할수록 높습니다. (일식 아님, 마감 첫날(D-3) 기준)

| 위성 | 06시 | 08시 | 10시 | 12시 | 14시 | 16시 | 18시 | 20시 | 22시 |
|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| [오펜스](../moons/offense.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.18">3%</span> | <span class="lc-heat" style="--p:0.46">21%</span> | <span class="lc-heat" style="--p:0.70">48%</span> | <span class="lc-heat" style="--p:0.84">70%</span> | <span class="lc-heat" style="--p:0.87">75%</span> | <span class="lc-heat" style="--p:0.87">76%</span> | <span class="lc-heat" style="--p:0.87">76%</span> |
| [애더먼스](../moons/adamance.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.12">1%</span> | <span class="lc-heat" style="--p:0.23">5%</span> | <span class="lc-heat" style="--p:0.45">20%</span> | <span class="lc-heat" style="--p:0.81">66%</span> | <span class="lc-heat" style="--p:0.82">68%</span> |
| [엠브리온](../moons/embrion.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.12">2%</span> | <span class="lc-heat" style="--p:0.48">23%</span> | <span class="lc-heat" style="--p:0.63">40%</span> | <span class="lc-heat" style="--p:0.68">47%</span> | <span class="lc-heat" style="--p:0.74">55%</span> | <span class="lc-heat" style="--p:0.79">63%</span> | <span class="lc-heat" style="--p:0.81">65%</span> | <span class="lc-heat" style="--p:0.81">65%</span> |
| [다인](../moons/dine.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.18">3%</span> | <span class="lc-heat" style="--p:0.23">5%</span> | <span class="lc-heat" style="--p:0.29">9%</span> | <span class="lc-heat" style="--p:0.43">18%</span> | <span class="lc-heat" style="--p:0.60">36%</span> | <span class="lc-heat" style="--p:0.67">45%</span> | <span class="lc-heat" style="--p:0.67">45%</span> | <span class="lc-heat" style="--p:0.67">45%</span> |
| [익스페리멘테이션](../moons/experimentation.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.14">2%</span> | <span class="lc-heat" style="--p:0.32">10%</span> | <span class="lc-heat" style="--p:0.50">25%</span> | <span class="lc-heat" style="--p:0.62">38%</span> | <span class="lc-heat" style="--p:0.64">41%</span> | <span class="lc-heat" style="--p:0.64">42%</span> | <span class="lc-heat" style="--p:0.64">42%</span> | <span class="lc-heat" style="--p:0.64">42%</span> |
| [아터피스](../moons/artifice.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.08">1%</span> | <span class="lc-heat" style="--p:0.17">3%</span> | <span class="lc-heat" style="--p:0.27">7%</span> | <span class="lc-heat" style="--p:0.39">15%</span> | <span class="lc-heat" style="--p:0.51">26%</span> | <span class="lc-heat" style="--p:0.58">34%</span> | <span class="lc-heat" style="--p:0.63">40%</span> |
| [마치](../moons/march.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.04">1% 미만</span> | <span class="lc-heat" style="--p:0.11">1%</span> | <span class="lc-heat" style="--p:0.23">5%</span> | <span class="lc-heat" style="--p:0.36">13%</span> | <span class="lc-heat" style="--p:0.49">24%</span> | <span class="lc-heat" style="--p:0.59">35%</span> | <span class="lc-heat" style="--p:0.63">39%</span> | <span class="lc-heat" style="--p:0.63">39%</span> |
| [타이탄](../moons/titan.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.15">2%</span> | <span class="lc-heat" style="--p:0.29">9%</span> | <span class="lc-heat" style="--p:0.42">18%</span> | <span class="lc-heat" style="--p:0.55">30%</span> | <span class="lc-heat" style="--p:0.62">38%</span> | <span class="lc-heat" style="--p:0.62">39%</span> | <span class="lc-heat" style="--p:0.62">39%</span> | <span class="lc-heat" style="--p:0.62">39%</span> |
| [보우](../moons/vow.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.12">1%</span> | <span class="lc-heat" style="--p:0.25">6%</span> | <span class="lc-heat" style="--p:0.41">16%</span> | <span class="lc-heat" style="--p:0.59">34%</span> | <span class="lc-heat" style="--p:0.62">38%</span> | <span class="lc-heat" style="--p:0.62">38%</span> | <span class="lc-heat" style="--p:0.62">38%</span> |
| [어슈어런스](../moons/assurance.md) | <span class="lc-heat" style="--p:0.19">4%</span> | <span class="lc-heat" style="--p:0.28">8%</span> | <span class="lc-heat" style="--p:0.37">14%</span> | <span class="lc-heat" style="--p:0.45">21%</span> | <span class="lc-heat" style="--p:0.52">27%</span> | <span class="lc-heat" style="--p:0.57">32%</span> | <span class="lc-heat" style="--p:0.59">35%</span> | <span class="lc-heat" style="--p:0.60">36%</span> | <span class="lc-heat" style="--p:0.60">36%</span> |
| [렌드](../moons/rend.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.03">1% 미만</span> | <span class="lc-heat" style="--p:0.09">1%</span> | <span class="lc-heat" style="--p:0.14">2%</span> | <span class="lc-heat" style="--p:0.21">4%</span> | <span class="lc-heat" style="--p:0.27">7%</span> | <span class="lc-heat" style="--p:0.31">10%</span> | <span class="lc-heat" style="--p:0.33">11%</span> | <span class="lc-heat" style="--p:0.33">11%</span> |

시각은 스폰 배치의 곡선 시각이라 실제로 나오는 시각과 조금 다릅니다. ([그래프 읽는 법](../moons/forecast.md#그래프-읽는-법))

## 시간대

그 시각에 희귀도가 몇 %로 적용되는지입니다. (100% = 그대로, 0% = 안 나옴) 자세한 설명은 [생명체](index.md#시간대)에 있습니다.

하루 내내 거의 그대로입니다. 가장 낮을 때도 **97%**(22시)입니다.

<svg class="lc-curve" viewBox="0 0 560 210" role="img" aria-label="시간 곡선: 6시 100%, 8시 100%, 10시 100%, 12시 100%, 14시 100%, 16시 100%, 18시 100%, 20시 99%, 22시 97%"><line class="lc-curve__grid" x1="46" x2="544" y1="176.0" y2="176.0"/><text class="lc-curve__tick" x="40" y="180.0" text-anchor="end">0%</text><line class="lc-curve__grid" x1="46" x2="544" y1="95.0" y2="95.0"/><text class="lc-curve__tick" x="40" y="99.0" text-anchor="end">50%</text><line class="lc-curve__base" x1="46" x2="544" y1="14.0" y2="14.0"/><text class="lc-curve__tick" x="40" y="18.0" text-anchor="end">100%</text><text class="lc-curve__tick" x="46.0" y="198" text-anchor="middle">06시</text><text class="lc-curve__tick" x="108.2" y="198" text-anchor="middle">08시</text><text class="lc-curve__tick" x="170.5" y="198" text-anchor="middle">10시</text><text class="lc-curve__tick" x="232.8" y="198" text-anchor="middle">12시</text><text class="lc-curve__tick" x="295.0" y="198" text-anchor="middle">14시</text><text class="lc-curve__tick" x="357.2" y="198" text-anchor="middle">16시</text><text class="lc-curve__tick" x="419.5" y="198" text-anchor="middle">18시</text><text class="lc-curve__tick" x="481.8" y="198" text-anchor="middle">20시</text><text class="lc-curve__tick" x="544.0" y="198" text-anchor="middle">22시</text><polyline class="lc-curve__line" points="46.0,14.0 108.2,14.0 170.5,14.0 232.8,14.0 295.0,14.0 357.2,14.0 419.5,14.0 481.8,15.6 544.0,18.9"/><g class="lc-curve__pt"><title>06시: 100%</title><circle class="lc-curve__hit" cx="46.0" cy="14.0" r="11"/><circle class="lc-curve__dot" cx="46.0" cy="14.0" r="4"/></g><g class="lc-curve__pt"><title>08시: 100%</title><circle class="lc-curve__hit" cx="108.2" cy="14.0" r="11"/><circle class="lc-curve__dot" cx="108.2" cy="14.0" r="4"/></g><g class="lc-curve__pt"><title>10시: 100%</title><circle class="lc-curve__hit" cx="170.5" cy="14.0" r="11"/><circle class="lc-curve__dot" cx="170.5" cy="14.0" r="4"/></g><g class="lc-curve__pt"><title>12시: 100%</title><circle class="lc-curve__hit" cx="232.8" cy="14.0" r="11"/><circle class="lc-curve__dot" cx="232.8" cy="14.0" r="4"/></g><g class="lc-curve__pt"><title>14시: 100%</title><circle class="lc-curve__hit" cx="295.0" cy="14.0" r="11"/><circle class="lc-curve__dot" cx="295.0" cy="14.0" r="4"/></g><g class="lc-curve__pt"><title>16시: 100%</title><circle class="lc-curve__hit" cx="357.2" cy="14.0" r="11"/><circle class="lc-curve__dot" cx="357.2" cy="14.0" r="4"/></g><g class="lc-curve__pt"><title>18시: 100%</title><circle class="lc-curve__hit" cx="419.5" cy="14.0" r="11"/><circle class="lc-curve__dot" cx="419.5" cy="14.0" r="4"/></g><g class="lc-curve__pt"><title>20시: 99%</title><circle class="lc-curve__hit" cx="481.8" cy="15.6" r="11"/><circle class="lc-curve__dot" cx="481.8" cy="15.6" r="4"/></g><g class="lc-curve__pt"><title>22시: 97%</title><circle class="lc-curve__hit" cx="544.0" cy="18.9" r="11"/><circle class="lc-curve__dot" cx="544.0" cy="18.9" r="4"/></g></svg>

??? note "시각별 값"

    | 06시 | 08시 | 10시 | 12시 | 14시 | 16시 | 18시 | 20시 | 22시 |
    |--:|--:|--:|--:|--:|--:|--:|--:|--:|
    | 100% | 100% | 100% | 100% | 100% | 100% | 100% | 99% | 97% |

## 관련 문서

- [생명체 전체 비교](index.md)
- [감지·추격](detection.md)
- [체력·공격·상태](combat.md)
