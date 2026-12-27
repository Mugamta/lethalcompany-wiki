# 올가미 벼룩 (Snare Flea)

**Snare Flea** · 실내 몬스터

천장에 붙어 있다가 바로 밑을 지나가면 떨어져 머리에 달라붙습니다.

## 능력치

| 항목 | 값 |
|---|---|
| 체력 (Health) | 3 |
| 공격력 | 10 (달라붙음) |
| 공격 간격 | 2초 |
| 이동속도 (m/s) | 0 → 5.2 (서서히) |
| 파워 (Power level) · 최대 | 1 · 4 |
| 섬광탄·잽건 | 통함 |
| [레이더 점](../ship/index.md#몬스터-점-크기) (지름 m) | 1.19 |

표 읽는 법은 [생명체](index.md#표-읽는-법)에 있습니다.

## 감지·추격

- 천장에 붙어 있다가, 바로 밑(반경 2.15m, 아래로 20m)을 지나가면 떨어집니다.
- 달라붙으면 2초마다 피해 10을 줍니다.
- 달라붙는 순간 **들고 있던 물건을 전부 떨어뜨립니다**(`DropAllHeldItems`). 주머니 속 물건까지 모두입니다.
- 달라붙은 사람의 **목소리가 먹먹하게** 들립니다(500Hz 로우패스). 떨어지면 돌아옵니다.
- 떨어질 때 13m 안이면 화면이 흔들리고, 7m 안이면 공포가 오릅니다.

## 숨기·쫓기

- 숨을 천장은 대상에게 **안 보이는** 노드 중 대상에게 가장 가까운 곳을 고릅니다.
    - 실제 매달리는 지점은 천장 바로 밑에서 2.25m 안 무작위입니다.
    - 위로 20m 안에 천장이 없거나 4초 동안 끼어 못 움직이면 다른 노드를 고릅니다.
    - 노릴 사람이 없으면 정문 (Main entrance)에서 **중간쯤 떨어진** 노드로 갑니다. 노드를 정문에서 먼 순서로 세웠을 때 절반째 근처입니다. 정문 바로 앞이나 가장 깊은 곳은 고르지 않습니다.
- 떨어진 뒤에는 가장 가까운 사람을 쫓습니다. 속도는 0에서 초당 1.5씩 올라 최대 5.2m/s입니다.
- **10초** 동안 못 달라붙으면 다시 숨으러 갑니다.
- 천장에 매달린 채 죽으면 바닥으로 떨어집니다.

## 떼어 내기

- 달라붙은 채로 **건물 밖으로 나가면** 벼룩이 바로 죽습니다.
- 달라붙은 채로 [순간이동기](../ship/index.md#순간이동되는-순간)에 끌려가도 벼룩이 바로 죽습니다.
- 달라붙은 벼룩을 **한 대 때리거나 기절시키면**(섬광탄·잽건) 바로 떨어집니다. 죽여도 떨어집니다.
- 바닥에 있을 때 맞으면 달아납니다.
- **혼자 플레이**할 때는 체력이 15 이하가 되면 한 번 저절로 떨어져 줍니다(하루에 한 번).

## 여러 명일 때

- 떨어지는 대상은 **밑을 지나간 사람 누구나**입니다. 각자 자기 컴퓨터에서 판정합니다.
- 숨을 천장은 가장 가까운 사람 근처로 고릅니다.
    - 이때 **다른 벼룩이 이미 붙어 있는 사람은 뺍니다.** 벼룩이 여럿이면 다른 사람 쪽으로 갑니다.
- 한 명을 죽이면 그 자리 13m 안에서 다시 숨을 곳을 찾습니다. 시체 (Body)를 찾으러 온 동료가 걸리기 쉽습니다.
- 혼자 플레이 때 체력 15 이하에서 한 번 떨어져 주는 구제는 **여럿일 때는 없습니다.**

## 등장 확률

- **하루 동안**: 그날 한 마리 이상 나올 확률입니다. 마감 첫날(D-3) ~ 마감날(D-0) 범위이며, 마감이 가까울수록 높습니다.
- **한 번 뽑을 때**: 실내 몬스터를 한 마리 뽑을 때 이 몬스터가 나올 확률입니다. (희귀도 × [시간 곡선](#시간대)) 시각에 따라 달라지면 범위로 적었습니다.
- 몬스터를 죽이지 않았다고 보고 계산했습니다. 계산 방법은 [시간대별 기대 스폰](../moons/forecast.md#계산-방법)에 있습니다.
- 표에 없는 위성에는 나오지 않습니다.

| 위성 | 하루 동안 | 하루 동안 (일식) | 한 번 뽑을 때 | 희귀도 |
|---|--:|--:|--:|--:|
| [어슈어런스](../moons/assurance.md) | 79 ~ 80% | 80% | 27% | 93 |
| [타이탄](../moons/titan.md) | 76 ~ 77% | 76 ~ 77% | 9 ~ 10% | 54 |
| [애더먼스](../moons/adamance.md) | 73 ~ 75% | 75 ~ 76% | 13% | 41 |
| [마치](../moons/march.md) | 72% | 74 ~ 75% | 11% | 38 |
| [오펜스](../moons/offense.md) | 70 ~ 72% | 71 ~ 72% | 13% | 30 |
| [익스페리멘테이션](../moons/experimentation.md) | 63 ~ 64% | 62 ~ 64% | 23% | 51 |
| [보우](../moons/vow.md) | 57 ~ 58% | 61% | 13 ~ 14% | 48 |
| [렌드](../moons/rend.md) | 46 ~ 47% | 48 ~ 49% | 8% | 31 |
| [다인](../moons/dine.md) | 45 ~ 46% | 46% | 7 ~ 9% | 7 |
| [아터피스](../moons/artifice.md) | 43 ~ 47% | 48% | 6 ~ 7% | 77 |
| [엠브리온](../moons/embrion.md) | 30% | 30 ~ 31% | 5% | 15 |

### 시각별로 이미 나왔을 확률

그 시각의 스폰 배치까지 한 마리 이상 나왔을 확률입니다. 색이 진할수록 높습니다. (일식 아님, 마감 첫날(D-3) 기준)

| 위성 | 06시 | 08시 | 10시 | 12시 | 14시 | 16시 | 18시 | 20시 | 22시 |
|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| [어슈어런스](../moons/assurance.md) | <span class="lc-heat" style="--p:0.30">9%</span> | <span class="lc-heat" style="--p:0.45">20%</span> | <span class="lc-heat" style="--p:0.59">35%</span> | <span class="lc-heat" style="--p:0.71">50%</span> | <span class="lc-heat" style="--p:0.79">63%</span> | <span class="lc-heat" style="--p:0.85">72%</span> | <span class="lc-heat" style="--p:0.88">78%</span> | <span class="lc-heat" style="--p:0.89">79%</span> | <span class="lc-heat" style="--p:0.89">80%</span> |
| [타이탄](../moons/titan.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.25">6%</span> | <span class="lc-heat" style="--p:0.45">20%</span> | <span class="lc-heat" style="--p:0.64">41%</span> | <span class="lc-heat" style="--p:0.79">63%</span> | <span class="lc-heat" style="--p:0.86">74%</span> | <span class="lc-heat" style="--p:0.87">76%</span> | <span class="lc-heat" style="--p:0.87">76%</span> | <span class="lc-heat" style="--p:0.87">76%</span> |
| [애더먼스](../moons/adamance.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.13">2%</span> | <span class="lc-heat" style="--p:0.25">6%</span> | <span class="lc-heat" style="--p:0.48">23%</span> | <span class="lc-heat" style="--p:0.86">74%</span> | <span class="lc-heat" style="--p:0.87">75%</span> |
| [마치](../moons/march.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.09">1%</span> | <span class="lc-heat" style="--p:0.19">4%</span> | <span class="lc-heat" style="--p:0.35">12%</span> | <span class="lc-heat" style="--p:0.54">29%</span> | <span class="lc-heat" style="--p:0.72">52%</span> | <span class="lc-heat" style="--p:0.82">68%</span> | <span class="lc-heat" style="--p:0.85">72%</span> | <span class="lc-heat" style="--p:0.85">72%</span> |
| [오펜스](../moons/offense.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.19">4%</span> | <span class="lc-heat" style="--p:0.42">17%</span> | <span class="lc-heat" style="--p:0.66">43%</span> | <span class="lc-heat" style="--p:0.80">64%</span> | <span class="lc-heat" style="--p:0.83">70%</span> | <span class="lc-heat" style="--p:0.84">70%</span> | <span class="lc-heat" style="--p:0.84">70%</span> |
| [익스페리멘테이션](../moons/experimentation.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.19">4%</span> | <span class="lc-heat" style="--p:0.40">16%</span> | <span class="lc-heat" style="--p:0.63">39%</span> | <span class="lc-heat" style="--p:0.76">57%</span> | <span class="lc-heat" style="--p:0.79">62%</span> | <span class="lc-heat" style="--p:0.79">63%</span> | <span class="lc-heat" style="--p:0.79">63%</span> | <span class="lc-heat" style="--p:0.79">63%</span> |
| [보우](../moons/vow.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.15">2%</span> | <span class="lc-heat" style="--p:0.33">11%</span> | <span class="lc-heat" style="--p:0.52">27%</span> | <span class="lc-heat" style="--p:0.73">53%</span> | <span class="lc-heat" style="--p:0.76">58%</span> | <span class="lc-heat" style="--p:0.76">58%</span> | <span class="lc-heat" style="--p:0.76">58%</span> |
| [렌드](../moons/rend.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.08">1%</span> | <span class="lc-heat" style="--p:0.21">4%</span> | <span class="lc-heat" style="--p:0.34">12%</span> | <span class="lc-heat" style="--p:0.46">21%</span> | <span class="lc-heat" style="--p:0.57">32%</span> | <span class="lc-heat" style="--p:0.64">41%</span> | <span class="lc-heat" style="--p:0.68">46%</span> | <span class="lc-heat" style="--p:0.68">47%</span> |
| [다인](../moons/dine.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.20">4%</span> | <span class="lc-heat" style="--p:0.24">6%</span> | <span class="lc-heat" style="--p:0.30">9%</span> | <span class="lc-heat" style="--p:0.43">19%</span> | <span class="lc-heat" style="--p:0.60">36%</span> | <span class="lc-heat" style="--p:0.67">45%</span> | <span class="lc-heat" style="--p:0.68">46%</span> | <span class="lc-heat" style="--p:0.68">46%</span> |
| [아터피스](../moons/artifice.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.09">1%</span> | <span class="lc-heat" style="--p:0.18">3%</span> | <span class="lc-heat" style="--p:0.29">8%</span> | <span class="lc-heat" style="--p:0.41">17%</span> | <span class="lc-heat" style="--p:0.52">27%</span> | <span class="lc-heat" style="--p:0.60">36%</span> | <span class="lc-heat" style="--p:0.66">43%</span> |
| [엠브리온](../moons/embrion.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.06">1% 미만</span> | <span class="lc-heat" style="--p:0.30">9%</span> | <span class="lc-heat" style="--p:0.41">17%</span> | <span class="lc-heat" style="--p:0.45">20%</span> | <span class="lc-heat" style="--p:0.49">24%</span> | <span class="lc-heat" style="--p:0.54">29%</span> | <span class="lc-heat" style="--p:0.55">30%</span> | <span class="lc-heat" style="--p:0.55">30%</span> |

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
