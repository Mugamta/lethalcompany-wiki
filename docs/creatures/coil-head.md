# 코일헤드 (Coil-Head)

**Coil-Head** · 실내 몬스터

보고 있으면 멈추고, 안 보면 빠르게 다가옵니다.

## 능력치

| 항목 | 값 |
|---|---|
| 체력 (Health) | 불가 |
| 공격력 | 90 |
| 공격 간격 | 0.2초 |
| 이동속도 (m/s) | 14.5 (안 볼 때) |
| 파워 (Power level) · 최대 | 1 · 5 |
| 섬광탄·잽건 | 통함 |
| [레이더 점](../ship/index.md#몬스터-점-크기) (지름 m) | 1.19 |
| 상태 번호 | 1 추격 |

표 읽는 법은 [생명체](index.md#표-읽는-법)에 있습니다.

## 감지·추격

- **추격 시작** (둘 중 하나)
    - 방향 상관없이 벽 없이 30m 안에 있고, 다가가는 길이 플레이어 시야에 안 걸림
    - 플레이어가 코일헤드를 봄 (68° / 60m)
- **끝**: 40m 넘게 멀어지고, 시야(180° / 140m)가 4.5초 끊기면 포기합니다.

## 공격

- 닿으면 **피해 90**. 0.2초 뒤 다시 때릴 수 있어 사실상 즉사입니다.
- 누군가 보고 있어 멈춘 동안에는 때리지 않습니다.
- **멈춘 코일헤드는 몸이 단단해** 지나갈 수 없습니다. 움직이는 동안에는 몸을 통과합니다.
    - 굳는 건 내가 0.75m 넘게 떨어져 있을 때입니다.
- 사람을 때린 뒤 7초 동안은 추격 포기(40m·4.5초) 판정을 하지 않습니다.
- 추격 속도는 **14.5m/s**, 돌아다닐 때 6m/s입니다.

## 지쳐서 쉬기

- 추격 중 **움직인 시간이 9초**가 쌓이면 멈춰서 쉽니다(쉬는 시간 약 20초).
- 제자리걸음(0.65초에 0.5m도 못 감)은 0.2배로만 쌓입니다.
- 쉬는 동안은 아무도 안 봐도 움직이지 않습니다. 이때 지나가면 됩니다.
- 쉬기가 끝난 직후 0.45초 동안은 때리지 않습니다.
- 광산 (Mineshaft) 엘리베이터 안(1m 안)에서 멈춰 있으면, 멈춘 동안에도 움직인 시간이 0.5배로 쌓입니다.

## 여러 명일 때

- 시야와 상관없이 **가장 가까운 사람**을 쫓습니다. 다른 사람이 1.5m 넘게 더 가까워야 대상이 바뀝니다.
- **누구 한 명이라도** 보고 있으면 멈춥니다. 쫓기는 사람이 아니어도 됩니다.
    - 죽어서 관전 중인 사람은 세지 않습니다.
    - 그래서 한 명이 계속 지켜보는 동안 다른 사람이 지나가거나 문을 열 수 있습니다.
- 추격을 그만두는 조건(40m·4.5초)은 **가장 가까운 사람** 기준입니다.
- 노릴 사람이 없는데 아무도 안 보는 상태가 1초 넘으면 순찰로 돌아갑니다.

## 등장 확률

- **하루 동안**: 그날 한 마리 이상 나올 확률입니다. 마감 첫날(D-3) ~ 마감날(D-0) 범위이며, 마감이 가까울수록 높습니다.
- **한 번 뽑을 때**: 실내 몬스터를 한 마리 뽑을 때 이 몬스터가 나올 확률입니다. (희귀도 × [시간 곡선](#시간대)) 시각에 따라 달라지면 범위로 적었습니다.
- 몬스터를 죽이지 않았다고 보고 계산했습니다. 계산 방법은 [시간대별 기대 스폰](../moons/forecast.md#계산-방법)에 있습니다.
- 표에 없는 위성에는 나오지 않습니다.

| 위성 | 하루 동안 | 하루 동안 (일식) | 한 번 뽑을 때 | 희귀도 |
|---|--:|--:|--:|--:|
| [타이탄](../moons/titan.md) | 78 ~ 79% | 79 ~ 80% | 10 ~ 11% | 59 |
| [오펜스](../moons/offense.md) | 67% | 67% | 11% | 27 |
| [렌드](../moons/rend.md) | 59 ~ 60% | 61% | 11% | 43 |
| [아터피스](../moons/artifice.md) | 47 ~ 50% | 52% | 7% | 86 |
| [엠브리온](../moons/embrion.md) | 46 ~ 47% | 45% | 8 ~ 9% | 25 |
| [애더먼스](../moons/adamance.md) | 42% | 42 ~ 43% | 3 ~ 4% | 17 |
| [다인](../moons/dine.md) | 35% | 35 ~ 36% | 5 ~ 6% | 5 |
| [마치](../moons/march.md) | 28 ~ 29% | 29 ~ 30% | 3% | 10 |
| [보우](../moons/vow.md) | 9 ~ 10% | 10% | 2% | 6 |

### 시각별로 이미 나왔을 확률

그 시각의 스폰 배치까지 한 마리 이상 나왔을 확률입니다. 색이 진할수록 높습니다. (일식 아님, 마감 첫날(D-3) 기준)

| 위성 | 06시 | 08시 | 10시 | 12시 | 14시 | 16시 | 18시 | 20시 | 22시 |
|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| [타이탄](../moons/titan.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.26">7%</span> | <span class="lc-heat" style="--p:0.48">23%</span> | <span class="lc-heat" style="--p:0.67">45%</span> | <span class="lc-heat" style="--p:0.82">67%</span> | <span class="lc-heat" style="--p:0.88">78%</span> | <span class="lc-heat" style="--p:0.89">79%</span> | <span class="lc-heat" style="--p:0.89">79%</span> | <span class="lc-heat" style="--p:0.89">79%</span> |
| [오펜스](../moons/offense.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.17">3%</span> | <span class="lc-heat" style="--p:0.40">16%</span> | <span class="lc-heat" style="--p:0.64">41%</span> | <span class="lc-heat" style="--p:0.78">61%</span> | <span class="lc-heat" style="--p:0.82">67%</span> | <span class="lc-heat" style="--p:0.82">67%</span> | <span class="lc-heat" style="--p:0.82">67%</span> |
| [렌드](../moons/rend.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.10">1%</span> | <span class="lc-heat" style="--p:0.24">6%</span> | <span class="lc-heat" style="--p:0.40">16%</span> | <span class="lc-heat" style="--p:0.54">29%</span> | <span class="lc-heat" style="--p:0.65">42%</span> | <span class="lc-heat" style="--p:0.73">53%</span> | <span class="lc-heat" style="--p:0.76">57%</span> | <span class="lc-heat" style="--p:0.77">59%</span> |
| [아터피스](../moons/artifice.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.08">1%</span> | <span class="lc-heat" style="--p:0.18">3%</span> | <span class="lc-heat" style="--p:0.29">8%</span> | <span class="lc-heat" style="--p:0.42">17%</span> | <span class="lc-heat" style="--p:0.54">30%</span> | <span class="lc-heat" style="--p:0.63">40%</span> | <span class="lc-heat" style="--p:0.68">47%</span> |
| [엠브리온](../moons/embrion.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.09">1%</span> | <span class="lc-heat" style="--p:0.39">15%</span> | <span class="lc-heat" style="--p:0.52">27%</span> | <span class="lc-heat" style="--p:0.56">32%</span> | <span class="lc-heat" style="--p:0.61">38%</span> | <span class="lc-heat" style="--p:0.67">45%</span> | <span class="lc-heat" style="--p:0.68">46%</span> | <span class="lc-heat" style="--p:0.68">46%</span> |
| [애더먼스](../moons/adamance.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.06">1% 미만</span> | <span class="lc-heat" style="--p:0.14">2%</span> | <span class="lc-heat" style="--p:0.27">7%</span> | <span class="lc-heat" style="--p:0.63">39%</span> | <span class="lc-heat" style="--p:0.65">42%</span> |
| [다인](../moons/dine.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.17">3%</span> | <span class="lc-heat" style="--p:0.20">4%</span> | <span class="lc-heat" style="--p:0.26">7%</span> | <span class="lc-heat" style="--p:0.37">14%</span> | <span class="lc-heat" style="--p:0.53">28%</span> | <span class="lc-heat" style="--p:0.59">35%</span> | <span class="lc-heat" style="--p:0.59">35%</span> | <span class="lc-heat" style="--p:0.59">35%</span> |
| [마치](../moons/march.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.04">1% 미만</span> | <span class="lc-heat" style="--p:0.10">1%</span> | <span class="lc-heat" style="--p:0.18">3%</span> | <span class="lc-heat" style="--p:0.29">9%</span> | <span class="lc-heat" style="--p:0.42">18%</span> | <span class="lc-heat" style="--p:0.51">26%</span> | <span class="lc-heat" style="--p:0.53">29%</span> | <span class="lc-heat" style="--p:0.53">29%</span> |
| [보우](../moons/vow.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.04">1% 미만</span> | <span class="lc-heat" style="--p:0.12">2%</span> | <span class="lc-heat" style="--p:0.19">4%</span> | <span class="lc-heat" style="--p:0.30">9%</span> | <span class="lc-heat" style="--p:0.32">10%</span> | <span class="lc-heat" style="--p:0.32">10%</span> | <span class="lc-heat" style="--p:0.32">10%</span> |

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
