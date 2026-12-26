# 벙커 거미 (Bunker Spider)

**Bunker Spider** · 실내 몬스터

거미줄을 치고 기다리다, 보이거나 거미줄을 밟으면 쫓아옵니다.

## 능력치

| 항목 | 값 |
|---|---|
| 체력 (Health) | 5 |
| 공격력 | 90 |
| 공격 간격 | 1초 |
| 이동속도 (m/s) | 4.25 · 추격 4.4~5.04 |
| 파워 (Power level) · 최대 | 2 · 1 |
| 섬광탄·잽건 | 통함 |
| [레이더 점](../ship/index.md#몬스터-점-크기) (지름 m) | 0.92 |
| 상태 번호 | 2 공격/추격 |

표 읽는 법은 [생명체](index.md#표-읽는-법)에 있습니다.

## 감지·추격

- **감지**: 시야 80° / 15m (2m 무관). 거미줄을 치며 돌아다닐 때(상태 0)만 씁니다.
- **벽에 붙어 기다릴 때**(상태 1): 시야가 아니라 거리로 봅니다.
    - 벽 없이 **5m 안**에 들어오면 방향과 상관없이 바로 쫓아옵니다.
    - 10m 안이면 그쪽으로 몸을 돌립니다.
    - 거미줄이 다 쳐지지 않았으면 벽에서 11초 기다린 뒤 다시 거미줄을 치러 갑니다.
- **멀리서 지켜보기**: 처음 본 사람이 8m보다 멀면 그 자리에 서서 지켜봅니다.
    - 그 사람이 5m 안으로 오거나 기절시키면 달려들고, 벽에 가리면 그만둡니다.
- **추격 시간**: 12.5초
- **거미줄을 밟으면** 다음 중 하나일 때 추격합니다.
    - 둥지에서 25m 안
    - 거미에서 15m 안

## 거미줄

- 거미줄에 걸리면 이동이 방해됩니다(`isMovementHindered`). 속도 ÷(2 × 배율).
- 방해받으며 걸으면 스태미나 (Stamina)가 빨리 줄어듭니다. ([플레이어](../player/index.md))
- 거미는 하루에 거미줄을 **6~8개** 칩니다. 그보다 많아지면 더 치지 않습니다.
- 거미줄은 **둥지** 주변을 돌아다니며 칩니다. 둥지는 나온 벤트 (Vent)에서 세 번째로 가까운 AI 지점이라, 거미줄은 대개 **나온 벤트 근처**에 몰립니다.
- 거미줄은 삽·칼 등으로 **때리면 끊어집니다.**
- 걸린 거미줄 하나마다 이동 배율이 2.5배 커집니다(겹쳐 걸리면 더 느려짐).
- 걸린 사람이 순간이동하면 풀립니다. ([순간이동되는 순간](../ship/index.md#순간이동되는-순간))
- **버그** (코드로 확인): 내가 거미줄에 걸려 있는 동안 **다른 사람**이 순간이동하거나 출입구를 쓰면, 거미줄이 나를 한 번 더 건 것으로 칩니다.
    - 거미줄에서 나와도 그만큼의 이동 방해(속도 ÷5, 점프 불가)가 남습니다. 죽거나 그날이 끝나야 풀립니다.

## 공격과 시체

- 닿으면 **피해 90**, 1초마다. 벽에 붙어 있는 동안은 공격하지 않습니다.
- 물고 나서 0.5초 동안은 거의 멈춥니다.
- **다칠수록 빨라집니다.** 추격 속도는 체력 3 이상 4.4, 2일 때 4.58, 1일 때 5.04m/s입니다.
- 죽인 플레이어의 시체 (Body)를 거미줄로 감아 들고 다니다가 **천장에 매답니다.** 시체 3.7m 안에 오면 집고, 약 4초 동안 감습니다.

## 여러 명일 때

- 처음에는 보이는 사람 중 **가장 가까운 사람**을 노립니다.
- 8m 넘게 떨어져서 지켜보는 중에는 보이는 사람 중 가장 가까운 사람으로 바뀝니다(2m 버퍼).
    - 다른 사람이 거미줄을 밟거나 때리면 그 사람에게 달려듭니다.
- 한번 **달려들기 시작하면 대상을 바꾸지 않습니다.** 다른 사람이 거미줄을 밟거나 때려도 그대로입니다.
    - 대상이 죽거나, 둥지에서 12m·거미에서 5m 넘게 떨어진 상태로 12.5초가 지나야 끝납니다.
- 물기(피해 90)는 대상이 아니어도 닿은 사람 누구나 맞습니다.

## 등장 확률

- **하루 동안**: 그날 한 마리 이상 나올 확률입니다. 마감 첫날(D-3) ~ 마감날(D-0) 범위이며, 마감이 가까울수록 높습니다.
- **한 번 뽑을 때**: 실내 몬스터를 한 마리 뽑을 때 이 몬스터가 나올 확률입니다. (희귀도 × [시간 곡선](#시간대)) 시각에 따라 달라지면 범위로 적었습니다.
- 몬스터를 죽이지 않았다고 보고 계산했습니다. 계산 방법은 [시간대별 기대 스폰](../moons/forecast.md#계산-방법)에 있습니다.
- 표에 없는 위성에는 나오지 않습니다.

| 위성 | 하루 동안 | 하루 동안 (일식) | 한 번 뽑을 때 | 희귀도 |
|---|--:|--:|--:|--:|
| [마치](../moons/march.md) | 83 ~ 84% | 84% | 18 ~ 19% | 64 |
| [애더먼스](../moons/adamance.md) | 81% | 83% | 20% | 61 |
| [오펜스](../moons/offense.md) | 79 ~ 80% | 80% | 19% | 46 |
| [타이탄](../moons/titan.md) | 75% | 76% | 10 ~ 11% | 59 |
| [어슈어런스](../moons/assurance.md) | 60 ~ 61% | 61% | 20% | 69 |
| [익스페리멘테이션](../moons/experimentation.md) | 54 ~ 56% | 54 ~ 56% | 26% | 58 |
| [렌드](../moons/rend.md) | 52 ~ 53% | 55% | 11% | 43 |
| [아터피스](../moons/artifice.md) | 48 ~ 52% | 53% | 8% | 100 |
| [보우](../moons/vow.md) | 42 ~ 43% | 44% | 11 ~ 12% | 40 |
| [엠브리온](../moons/embrion.md) | 39% | 38% | 7 ~ 8% | 23 |
| [다인](../moons/dine.md) | 24% | 25% | 4 ~ 5% | 4 |

### 시각별로 이미 나왔을 확률

그 시각의 스폰 배치까지 한 마리 이상 나왔을 확률입니다. 색이 진할수록 높습니다. (일식 아님, 마감 첫날(D-3) 기준)

| 위성 | 06시 | 08시 | 10시 | 12시 | 14시 | 16시 | 18시 | 20시 | 22시 |
|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| [마치](../moons/march.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.09">1%</span> | <span class="lc-heat" style="--p:0.24">6%</span> | <span class="lc-heat" style="--p:0.43">19%</span> | <span class="lc-heat" style="--p:0.64">41%</span> | <span class="lc-heat" style="--p:0.81">65%</span> | <span class="lc-heat" style="--p:0.90">81%</span> | <span class="lc-heat" style="--p:0.91">84%</span> | <span class="lc-heat" style="--p:0.91">84%</span> |
| [애더먼스](../moons/adamance.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.14">2%</span> | <span class="lc-heat" style="--p:0.28">8%</span> | <span class="lc-heat" style="--p:0.53">29%</span> | <span class="lc-heat" style="--p:0.90">80%</span> | <span class="lc-heat" style="--p:0.90">81%</span> |
| [오펜스](../moons/offense.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.23">5%</span> | <span class="lc-heat" style="--p:0.50">25%</span> | <span class="lc-heat" style="--p:0.74">55%</span> | <span class="lc-heat" style="--p:0.87">75%</span> | <span class="lc-heat" style="--p:0.89">80%</span> | <span class="lc-heat" style="--p:0.89">80%</span> | <span class="lc-heat" style="--p:0.89">80%</span> |
| [타이탄](../moons/titan.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.26">7%</span> | <span class="lc-heat" style="--p:0.47">22%</span> | <span class="lc-heat" style="--p:0.66">44%</span> | <span class="lc-heat" style="--p:0.80">64%</span> | <span class="lc-heat" style="--p:0.86">74%</span> | <span class="lc-heat" style="--p:0.86">75%</span> | <span class="lc-heat" style="--p:0.86">75%</span> | <span class="lc-heat" style="--p:0.86">75%</span> |
| [어슈어런스](../moons/assurance.md) | <span class="lc-heat" style="--p:0.27">7%</span> | <span class="lc-heat" style="--p:0.40">16%</span> | <span class="lc-heat" style="--p:0.51">26%</span> | <span class="lc-heat" style="--p:0.61">38%</span> | <span class="lc-heat" style="--p:0.69">47%</span> | <span class="lc-heat" style="--p:0.74">55%</span> | <span class="lc-heat" style="--p:0.77">59%</span> | <span class="lc-heat" style="--p:0.78">60%</span> | <span class="lc-heat" style="--p:0.78">60%</span> |
| [익스페리멘테이션](../moons/experimentation.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.19">4%</span> | <span class="lc-heat" style="--p:0.40">16%</span> | <span class="lc-heat" style="--p:0.59">35%</span> | <span class="lc-heat" style="--p:0.71">50%</span> | <span class="lc-heat" style="--p:0.73">53%</span> | <span class="lc-heat" style="--p:0.73">54%</span> | <span class="lc-heat" style="--p:0.73">54%</span> | <span class="lc-heat" style="--p:0.73">54%</span> |
| [렌드](../moons/rend.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.10">1%</span> | <span class="lc-heat" style="--p:0.24">6%</span> | <span class="lc-heat" style="--p:0.40">16%</span> | <span class="lc-heat" style="--p:0.53">28%</span> | <span class="lc-heat" style="--p:0.63">40%</span> | <span class="lc-heat" style="--p:0.69">48%</span> | <span class="lc-heat" style="--p:0.72">52%</span> | <span class="lc-heat" style="--p:0.72">52%</span> |
| [아터피스](../moons/artifice.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.11">1%</span> | <span class="lc-heat" style="--p:0.20">4%</span> | <span class="lc-heat" style="--p:0.32">10%</span> | <span class="lc-heat" style="--p:0.45">21%</span> | <span class="lc-heat" style="--p:0.57">32%</span> | <span class="lc-heat" style="--p:0.65">42%</span> | <span class="lc-heat" style="--p:0.70">48%</span> |
| [보우](../moons/vow.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.15">2%</span> | <span class="lc-heat" style="--p:0.31">10%</span> | <span class="lc-heat" style="--p:0.47">22%</span> | <span class="lc-heat" style="--p:0.63">40%</span> | <span class="lc-heat" style="--p:0.65">42%</span> | <span class="lc-heat" style="--p:0.65">42%</span> | <span class="lc-heat" style="--p:0.65">42%</span> |
| [엠브리온](../moons/embrion.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.10">1%</span> | <span class="lc-heat" style="--p:0.38">14%</span> | <span class="lc-heat" style="--p:0.49">24%</span> | <span class="lc-heat" style="--p:0.54">29%</span> | <span class="lc-heat" style="--p:0.58">33%</span> | <span class="lc-heat" style="--p:0.62">38%</span> | <span class="lc-heat" style="--p:0.63">39%</span> | <span class="lc-heat" style="--p:0.63">39%</span> |
| [다인](../moons/dine.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.14">2%</span> | <span class="lc-heat" style="--p:0.18">3%</span> | <span class="lc-heat" style="--p:0.22">5%</span> | <span class="lc-heat" style="--p:0.32">10%</span> | <span class="lc-heat" style="--p:0.44">19%</span> | <span class="lc-heat" style="--p:0.48">24%</span> | <span class="lc-heat" style="--p:0.49">24%</span> | <span class="lc-heat" style="--p:0.49">24%</span> |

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
