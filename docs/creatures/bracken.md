# 브래컨 (Bracken)

**Bracken** · 실내 몬스터

가장 가까운 사람에게 몰래 다가가 목을 꺾습니다. 들키면 물러나고, 몰리거나 마주 노려보다 분노합니다.

## 능력치

| 항목 | 값 |
|---|---|
| 체력 (Health) | 5 |
| 공격력 | 즉사 |
| 공격 간격 | — |
| 이동속도 (m/s) | 몰래 6 · 시체 (Body) 운반 4~9 · 분노 3→12 |
| 파워 (Power level) · 최대 | 3 · 1 |
| 섬광탄·잽건 | 통함 |
| [레이더 점](../ship/index.md#몬스터-점-크기) (지름 m) | 1.19 |
| 상태 번호 | 0 몰래 접근 · 1 피함/시체 운반 · 2 분노 |

표 읽는 법은 [생명체](index.md#표-읽는-법)에 있습니다.

## 감지·추격

- **평소**: 거리 제한 없이 가장 가까운 플레이어에게 몰래 다가갑니다.
- **몰래 접근**: 대상 시야에 안 걸리는 노드로 돌아서 오고, 4m 안이거나 다가가는 길이 대상에게 안 보이면 곧장 옵니다(6m/s).
- **들키면**: 플레이어가 브래컨을 보면(30° / 60m) 물러납니다.
    - 마지막으로 보인 뒤 **24초** 동안 물러납니다. 물러나는 속도는 0에서 초당 4.25씩 올라 최대 6m/s입니다.
    - 코드에는 11초로 물러나는 분기도 있지만, 그 횟수를 세는 값(`timesFoundSneaking`)이 오르지 않아 늘 24초입니다.
    - 시체를 들고 좋아하는 장소 8m 안에 있으면 3초만 물러납니다.
- **닿으면 상태와 상관없이 죽입니다.** 물러나는 중이어도 몸에 부딪히면 목을 꺾습니다. 시체를 들고 있거나 이미 죽이는 중일 때만 빼고.
- **분노**: 분노 수치(`angerMeter`)가 쌓이면 확률로 추격합니다. 가까이서 쳐다본다고 쌓이는 게 아닙니다.
    - **몰림**: 물러날 곳이 5m 안밖에 없고 그 자리에서 플레이어가 보이면, 0.2초마다 0.2씩 쌓입니다.
    - **마주 노려봄**: 들킨 뒤 다시 보일 때마다 낮은 확률로 멈춰서 1.25초 동안 노려봅니다. 이때 초당 1.5씩 쌓입니다.
        - 확률은 `횟수/70`이고, 볼 때마다 1씩 올라갑니다. 노려보고 나면 −6으로 돌아갑니다.
    - 쌓인 양이 1 늘 때마다 `0.09 × 분노 수치` 확률(최대 99%)로 분노합니다.
    - **맞으면** 분노 수치가 11이 되어 거의 바로 분노합니다.
    - 분노는 그때의 분노 수치만큼 초 동안 이어집니다. 끝나면 몰래 접근이 아니라 **물러나기**(상태 1)로 갑니다.
    - **분노할수록 길어집니다.** 분노할 때 분노 수치가 2.5 미만이면 위협 횟수(`timesThreatened`)가 1 오릅니다. 그리고 분노 수치에 `위협 횟수 / 1.75`가 더해집니다. 위협 횟수는 그날 줄지 않습니다.

## 시체 옮기기

- 죽인 플레이어의 시체를 들고 **좋아하는 장소**로 옮깁니다.
    - 좋아하는 장소 = 처음 정한 "정문 (Main entrance)에서 가장 먼 AI 지점"
- 옮기는 중 플레이어가 5m 안에 오거나 길이 시야에 걸리면 피해 다닙니다. 물러날 곳이 5m 안밖에 없으면 **시체를 내려놓습니다.**
- 기절하면 시체를 떨어뜨립니다.
- 시체를 내려놓은 곳 근처가 새 좋아하는 장소가 됩니다.

## 기절·분노

- 플레이어가 섬광탄·잽건으로 기절시키면 분노 수치가 **12**가 됩니다. 기절 (Stun)이 풀리면 거의 바로 분노합니다.
- 플레이어 외의 이유로 기절하면 분노 수치 2가 됩니다.
- 분노 중에 기절하면 분노 수치가 6으로 고정됩니다. 기절이 풀린 뒤 6초 더 분노합니다.
- 분노 중에 쫓을 플레이어가 건물 안에 없으면 **정문 6m 안**에서 기다립니다.

## 내는 소리

눈 없는 개가 들으면 이 몬스터 쪽으로 갑니다.

!!! note "실제로는 개가 듣지 못합니다"
    브래컨은 시설 밖으로 나갈 수 없고, 눈 없는 개는 시설 안에 들어오지 못합니다. 소리는 **소리 난 자리 둘레의 범위 안**에 있는 몬스터에게만 가고, 시설 안은 바깥과 멀리 떨어진 곳(지하)에 있습니다. 그래서 **평소 게임에서는 개가 이 소리를 들을 일이 없습니다.** 아래 값은 코드에 들어 있는 소리 이벤트 값입니다.

    이 소리를 실제로 듣는 건 시설 안의 다른 몬스터입니다. ([소리를 듣는 다른 몬스터](noise.md#소리를-듣는-다른-몬스터): 비축 벌레, 집사, 가면 쓴 사람, 맨이터 아기, 포자 도마뱀, 시체꽃 등)

| 소리 | 범위 | 크기 | 개가 바로 분노 |
|---|--:|--:|--:|
| 소리 | 7m | 0.8 | 7m 전부 |

## 같이 보면 좋은 값

- `isInAngerMode`: 분노 중
- `carryingPlayerBody`: 시체를 옮기는 중

## 여러 명일 때

- 대상은 언제나 시설 안에서 **가장 가까운 사람**입니다(거리·시야 무관). 다른 사람이 1.5m 넘게 더 가까워야 바뀝니다.
- **누가 보든** 들킵니다. 들킨 브래컨은 본 사람이 아니라 **가장 가까운 사람**에게서 멀어지는 쪽으로 물러납니다.
- 누군가 보고 있는 동안에는 0.5초마다 물러나는 시간이 처음부터 다시 시작됩니다. 여러 명이 번갈아 보면 계속 물러나 있습니다.
    - 대신 볼 때마다 "마주 노려봄" 확률도 1씩 오릅니다(`횟수/70`). 이 값은 한 마리에 하나라 여러 명이 보면 빨리 오릅니다.
- 몰림(물러날 곳이 5m 안밖에 없음)은 대상(가장 가까운 사람) 기준입니다.
- 분노하면 가장 가까운 사람을 쫓습니다. 쫓는 중에도 다른 사람이 1.5m 넘게 더 가까워지면 그 사람으로 바꿉니다.

## 등장 확률

- **하루 동안**: 그날 한 마리 이상 나올 확률입니다. 마감 첫날(D-3) ~ 마감날(D-0) 범위이며, 마감이 가까울수록 높습니다.
- **한 번 뽑을 때**: 실내 몬스터를 한 마리 뽑을 때 이 몬스터가 나올 확률입니다. (희귀도 × [시간 곡선](#시간대)) 시각에 따라 달라지면 범위로 적었습니다.
- 몬스터를 죽이지 않았다고 보고 계산했습니다. 계산 방법은 [시간대별 기대 스폰](../moons/forecast.md#계산-방법)에 있습니다.
- 표에 없는 위성에는 나오지 않습니다.

| 위성 | 하루 동안 | 하루 동안 (일식) | 한 번 뽑을 때 | 희귀도 |
|---|--:|--:|--:|--:|
| [마치](../moons/march.md) | 66 ~ 67% | 52% | 6 ~ 13% | 47 |
| [타이탄](../moons/titan.md) | 62 ~ 66% | 53 ~ 54% | 5 ~ 10% | 62 |
| [보우](../moons/vow.md) | 56 ~ 58% | 44 ~ 45% | 11 ~ 22% | 80 |
| [애더먼스](../moons/adamance.md) | 56 ~ 57% | 34% | 3 ~ 8% | 33 |
| [렌드](../moons/rend.md) | 47 ~ 49% | 32 ~ 33% | 6 ~ 12% | 51 |
| [아터피스](../moons/artifice.md) | 44 ~ 45% | 28% | 4 ~ 8% | 100 |
| [다인](../moons/dine.md) | 35 ~ 37% | 22 ~ 23% | 4 ~ 10% | 9 |
| [어슈어런스](../moons/assurance.md) | 8% | 6% | 2 ~ 4% | 14 |
| [익스페리멘테이션](../moons/experimentation.md) | 6% | 4 ~ 5% | 3 ~ 5% | 13 |
| [오펜스](../moons/offense.md) | 5 ~ 6% | 3% | 0 ~ 1% | 3 |
| [엠브리온](../moons/embrion.md) | 3% | 2% | 0 ~ 1% | 3 |

### 시각별로 이미 나왔을 확률

그 시각의 스폰 배치까지 한 마리 이상 나왔을 확률입니다. 색이 진할수록 높습니다. (일식 아님, 마감 첫날(D-3) 기준)

| 위성 | 06시 | 08시 | 10시 | 12시 | 14시 | 16시 | 18시 | 20시 | 22시 |
|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| [마치](../moons/march.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.05">1% 미만</span> | <span class="lc-heat" style="--p:0.16">2%</span> | <span class="lc-heat" style="--p:0.31">10%</span> | <span class="lc-heat" style="--p:0.52">27%</span> | <span class="lc-heat" style="--p:0.71">50%</span> | <span class="lc-heat" style="--p:0.80">64%</span> | <span class="lc-heat" style="--p:0.82">67%</span> | <span class="lc-heat" style="--p:0.82">67%</span> |
| [타이탄](../moons/titan.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.17">3%</span> | <span class="lc-heat" style="--p:0.36">13%</span> | <span class="lc-heat" style="--p:0.56">31%</span> | <span class="lc-heat" style="--p:0.73">54%</span> | <span class="lc-heat" style="--p:0.81">65%</span> | <span class="lc-heat" style="--p:0.81">66%</span> | <span class="lc-heat" style="--p:0.81">66%</span> | <span class="lc-heat" style="--p:0.81">66%</span> |
| [보우](../moons/vow.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.14">2%</span> | <span class="lc-heat" style="--p:0.35">12%</span> | <span class="lc-heat" style="--p:0.55">30%</span> | <span class="lc-heat" style="--p:0.74">55%</span> | <span class="lc-heat" style="--p:0.76">58%</span> | <span class="lc-heat" style="--p:0.76">58%</span> | <span class="lc-heat" style="--p:0.76">58%</span> |
| [애더먼스](../moons/adamance.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.07">0%</span> | <span class="lc-heat" style="--p:0.16">3%</span> | <span class="lc-heat" style="--p:0.37">14%</span> | <span class="lc-heat" style="--p:0.74">55%</span> | <span class="lc-heat" style="--p:0.75">57%</span> |
| [렌드](../moons/rend.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.08">1%</span> | <span class="lc-heat" style="--p:0.20">4%</span> | <span class="lc-heat" style="--p:0.34">12%</span> | <span class="lc-heat" style="--p:0.48">23%</span> | <span class="lc-heat" style="--p:0.60">36%</span> | <span class="lc-heat" style="--p:0.67">44%</span> | <span class="lc-heat" style="--p:0.70">48%</span> | <span class="lc-heat" style="--p:0.70">49%</span> |
| [아터피스](../moons/artifice.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.08">1%</span> | <span class="lc-heat" style="--p:0.17">3%</span> | <span class="lc-heat" style="--p:0.29">8%</span> | <span class="lc-heat" style="--p:0.42">18%</span> | <span class="lc-heat" style="--p:0.54">29%</span> | <span class="lc-heat" style="--p:0.62">39%</span> | <span class="lc-heat" style="--p:0.66">44%</span> |
| [다인](../moons/dine.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.15">2%</span> | <span class="lc-heat" style="--p:0.19">4%</span> | <span class="lc-heat" style="--p:0.25">6%</span> | <span class="lc-heat" style="--p:0.39">15%</span> | <span class="lc-heat" style="--p:0.55">31%</span> | <span class="lc-heat" style="--p:0.60">36%</span> | <span class="lc-heat" style="--p:0.60">37%</span> | <span class="lc-heat" style="--p:0.60">37%</span> |
| [어슈어런스](../moons/assurance.md) | <span class="lc-heat" style="--p:0.08">1%</span> | <span class="lc-heat" style="--p:0.12">2%</span> | <span class="lc-heat" style="--p:0.16">3%</span> | <span class="lc-heat" style="--p:0.20">4%</span> | <span class="lc-heat" style="--p:0.23">5%</span> | <span class="lc-heat" style="--p:0.26">7%</span> | <span class="lc-heat" style="--p:0.28">8%</span> | <span class="lc-heat" style="--p:0.28">8%</span> | <span class="lc-heat" style="--p:0.28">8%</span> |
| [익스페리멘테이션](../moons/experimentation.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.05">1% 미만</span> | <span class="lc-heat" style="--p:0.13">2%</span> | <span class="lc-heat" style="--p:0.19">4%</span> | <span class="lc-heat" style="--p:0.24">6%</span> | <span class="lc-heat" style="--p:0.25">6%</span> | <span class="lc-heat" style="--p:0.25">6%</span> | <span class="lc-heat" style="--p:0.25">6%</span> | <span class="lc-heat" style="--p:0.25">6%</span> |
| [오펜스](../moons/offense.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.03">1% 미만</span> | <span class="lc-heat" style="--p:0.11">1%</span> | <span class="lc-heat" style="--p:0.18">3%</span> | <span class="lc-heat" style="--p:0.23">5%</span> | <span class="lc-heat" style="--p:0.24">6%</span> | <span class="lc-heat" style="--p:0.24">6%</span> | <span class="lc-heat" style="--p:0.24">6%</span> |
| [엠브리온](../moons/embrion.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.03">1% 미만</span> | <span class="lc-heat" style="--p:0.09">1%</span> | <span class="lc-heat" style="--p:0.13">2%</span> | <span class="lc-heat" style="--p:0.14">2%</span> | <span class="lc-heat" style="--p:0.15">2%</span> | <span class="lc-heat" style="--p:0.16">3%</span> | <span class="lc-heat" style="--p:0.17">3%</span> | <span class="lc-heat" style="--p:0.17">3%</span> |

시각은 스폰 배치의 곡선 시각이라 실제로 나오는 시각과 조금 다릅니다. ([그래프 읽는 법](../moons/forecast.md#그래프-읽는-법))

## 시간대

그 시각에 희귀도가 몇 %로 적용되는지입니다. (100% = 그대로, 0% = 안 나옴) 자세한 설명은 [생명체](index.md#시간대)에 있습니다.

이른 시간에는 **47%**로 낮고, 늦을수록 올라갑니다.

<svg class="lc-curve" viewBox="0 0 560 210" role="img" aria-label="시간 곡선: 6시 47%, 8시 48%, 10시 55%, 12시 68%, 14시 84%, 16시 94%, 18시 95%, 20시 96%, 22시 98%"><line class="lc-curve__grid" x1="46" x2="544" y1="176.0" y2="176.0"/><text class="lc-curve__tick" x="40" y="180.0" text-anchor="end">0%</text><line class="lc-curve__grid" x1="46" x2="544" y1="95.0" y2="95.0"/><text class="lc-curve__tick" x="40" y="99.0" text-anchor="end">50%</text><line class="lc-curve__base" x1="46" x2="544" y1="14.0" y2="14.0"/><text class="lc-curve__tick" x="40" y="18.0" text-anchor="end">100%</text><text class="lc-curve__tick" x="46.0" y="198" text-anchor="middle">06시</text><text class="lc-curve__tick" x="108.2" y="198" text-anchor="middle">08시</text><text class="lc-curve__tick" x="170.5" y="198" text-anchor="middle">10시</text><text class="lc-curve__tick" x="232.8" y="198" text-anchor="middle">12시</text><text class="lc-curve__tick" x="295.0" y="198" text-anchor="middle">14시</text><text class="lc-curve__tick" x="357.2" y="198" text-anchor="middle">16시</text><text class="lc-curve__tick" x="419.5" y="198" text-anchor="middle">18시</text><text class="lc-curve__tick" x="481.8" y="198" text-anchor="middle">20시</text><text class="lc-curve__tick" x="544.0" y="198" text-anchor="middle">22시</text><polyline class="lc-curve__line" points="46.0,99.9 108.2,98.2 170.5,86.9 232.8,65.8 295.0,39.9 357.2,23.7 419.5,22.1 481.8,20.5 544.0,17.2"/><g class="lc-curve__pt"><title>06시: 47%</title><circle class="lc-curve__hit" cx="46.0" cy="99.9" r="11"/><circle class="lc-curve__dot" cx="46.0" cy="99.9" r="4"/></g><g class="lc-curve__pt"><title>08시: 48%</title><circle class="lc-curve__hit" cx="108.2" cy="98.2" r="11"/><circle class="lc-curve__dot" cx="108.2" cy="98.2" r="4"/></g><g class="lc-curve__pt"><title>10시: 55%</title><circle class="lc-curve__hit" cx="170.5" cy="86.9" r="11"/><circle class="lc-curve__dot" cx="170.5" cy="86.9" r="4"/></g><g class="lc-curve__pt"><title>12시: 68%</title><circle class="lc-curve__hit" cx="232.8" cy="65.8" r="11"/><circle class="lc-curve__dot" cx="232.8" cy="65.8" r="4"/></g><g class="lc-curve__pt"><title>14시: 84%</title><circle class="lc-curve__hit" cx="295.0" cy="39.9" r="11"/><circle class="lc-curve__dot" cx="295.0" cy="39.9" r="4"/></g><g class="lc-curve__pt"><title>16시: 94%</title><circle class="lc-curve__hit" cx="357.2" cy="23.7" r="11"/><circle class="lc-curve__dot" cx="357.2" cy="23.7" r="4"/></g><g class="lc-curve__pt"><title>18시: 95%</title><circle class="lc-curve__hit" cx="419.5" cy="22.1" r="11"/><circle class="lc-curve__dot" cx="419.5" cy="22.1" r="4"/></g><g class="lc-curve__pt"><title>20시: 96%</title><circle class="lc-curve__hit" cx="481.8" cy="20.5" r="11"/><circle class="lc-curve__dot" cx="481.8" cy="20.5" r="4"/></g><g class="lc-curve__pt"><title>22시: 98%</title><circle class="lc-curve__hit" cx="544.0" cy="17.2" r="11"/><circle class="lc-curve__dot" cx="544.0" cy="17.2" r="4"/></g></svg>

??? note "시각별 값"

    | 06시 | 08시 | 10시 | 12시 | 14시 | 16시 | 18시 | 20시 | 22시 |
    |--:|--:|--:|--:|--:|--:|--:|--:|--:|
    | 47% | 48% | 55% | 68% | 84% | 94% | 95% | 96% | 98% |

## 관련 문서

- [생명체 전체 비교](index.md)
- [감지·추격](detection.md)
- [체력·공격·상태](combat.md)
