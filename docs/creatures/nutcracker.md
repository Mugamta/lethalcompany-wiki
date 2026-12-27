# 호두까기 인형 (Nutcracker)

**Nutcracker** · 실내 몬스터

머리를 돌려 감시하고, 감시 중에 움직이면 산탄총을 쏩니다.

## 능력치

| 항목 | 값 |
|---|---|
| 체력 (Health) | 5 |
| 공격력 | 발차기 즉사 · 산탄총 100/40/20 |
| 공격 간격 | — |
| 이동속도 (m/s) | 5.5 · 조준 2.25 · 추격 7 |
| 파워 (Power level) · 최대 | 1 · 10 |
| 섬광탄·잽건 | 통함 |
| [레이더 점](../ship/index.md#몬스터-점-크기) (지름 m) | 0.90 |
| 상태 번호 | 2 공격/추격 |

표 읽는 법은 [생명체](index.md#표-읽는-법)에 있습니다.

## 감지·추격

1. 6~15초마다 머리를 돌려 감시할지 정합니다. 가장 가까운 플레이어가 27m 안이면 **반드시** 감시하고, 아니면 40% 확률입니다.
    - 이 시계는 **모든 호두까기 인형이 같이 씁니다.** 여러 마리가 있으면 같은 때에 감시를 시작합니다.
2. 감시 중 시야 70° / 60m 안에서 **움직이면** 쏘고 쫓아옵니다.
    - 무엇이 움직임인지는 [움직임 판정](#움직임-판정)에 있습니다.
3. 추격 중에는 시야 70° / 25m로 다시 찾습니다.
4. 12초 동안 대상을 못 보면 다시 감시로 돌아갑니다.

### 고개가 도는 순서

감시할 때 고개는 **항상 자기 왼쪽으로** 돌기 시작해 한 바퀴를 돕니다. 왼쪽 → 뒤 → 오른쪽 → 앞 순서입니다.

- 한 번에 45~94°씩 돌고 멈춰서 1~3초 봅니다. 앞 5m 안이 벽으로 막혀 있으면 1초만 봅니다.
- 한 바퀴는 보통 9~14초(5~6번 멈춤)입니다. 벽이 가까우면 6초쯤입니다.
- 시야가 좌우 70°라서, 감시를 시작한 뒤 나를 보게 되는 때는 서 있는 쪽에 따라 다릅니다.

| 호두까기 인형 기준 | 보통 | 벽이 가까울 때 |
|---|--:|--:|
| 왼쪽 옆 | 바로 (약 1초) | 바로 |
| 뒤 | 약 2~4초 뒤 | 약 2초 뒤 |
| 오른쪽 옆 | 약 **4~7초** 뒤 | 약 3초 뒤 |

- 그래서 감시가 시작될 때 **오른쪽 옆**에 있으면 숨을 시간이 가장 깁니다.
- 코드와 에셋으로 확인했고, 게임 안에서는 확인하지 않았습니다.

## 움직임 판정

**보이는 동안** 아래 중 하나라도 해당하면 공격 상태가 됩니다. 판정은 각자 자기 컴퓨터에서 합니다.

### 보이는 조건

- 감시를 시작하고 **0.75초 뒤**부터 판정합니다.
- 내 카메라가 호두까기 인형 눈에서 60m 안이고, 벽에 가리지 않아야 합니다.
- 호두까기 인형 시선에서 70° 안이어야 합니다. 1m 안이면 각도는 상관없습니다.

### 움직임으로 치는 것

| 움직임 | 조건 | 거리 |
|---|---|---|
| 위치 변화 | 기준 위치에서 약 0.49m 넘게 벗어남. 그 뒤 0.05초 동안 | 제한 없음 |
| 웅크리기·일어서기 | 자세를 바꾼 뒤 0.25초 동안 | 제한 없음 |
| 감정표현 | 하는 동안 계속 | 제한 없음 |
| 시점 돌리기 | 누적값(프레임마다 회전각 × 프레임 시간)이 0.1을 넘음 | 10m 안 |

- **위치 변화**
    - 기준 위치는 마지막으로 다른 컴퓨터에 전송한 내 위치입니다. 벗어나면 그 자리가 새 기준이 됩니다.
    - 다른 플레이어가 10m 안에 있으면 **약 0.32m**, 특수 상호작용 중이면 약 0.24m로 줄어듭니다.
    - 원인과 속도는 보지 않습니다. 위아래도 포함되고, 천천히 움직여도 쌓입니다.
- **시점 돌리기**
    - 프레임이 일정하면 60fps에서 약 6°, 144fps에서 약 14°입니다.
    - 보이는 동안만 쌓이고, 감시를 새로 시작할 때 0이 됩니다. 나눠 돌려도 쌓입니다.
    - 10m 밖에서 돌린 양도 쌓여 있다가, 10m 안에 들어오면 걸립니다.

### 상황별

| 상황 | 걸리나 |
|---|---|
| 텔레포트 | 도착한 곳이 보이면 걸림. 안 보이는 곳으로 가면 보통 안 걸림 |
| 제트팩 | 위 거리만큼 움직이면 걸림 |
| 넉백·밀려남 | 위 거리만큼 밀리면 걸림. 피해만 받고 안 밀리면 안 걸림 |
| [점액](gunkfish.md#점액)에 미끄러짐 | 위 거리만큼 미끄러지면 걸림. 밟기만 하면 안 걸림 |
| 점프·낙하 | 위아래로 위 거리만큼 움직이면 걸림 |
| 말하기·소리, 아이템 사용·줍기·교체 | 이것만으로는 안 걸림 |

### 움직임과 상관없이 공격

- **플레이어가 때리면** 순찰·감시 중 모두 때린 사람을 대상으로 공격합니다.
- 공격 상태가 아닐 때 **발차기**를 하면 차인 사람을 대상으로 공격 상태가 됩니다.

## 여러 명일 때

**대상은 한 명뿐입니다.** 범위 안 모두를 한꺼번에 공격하지 않습니다.

- 감시 중 **가장 먼저 움직인 사람**이 대상이 됩니다. 판정은 각자 자기 컴퓨터에서 합니다.
- 조준·발사는 **대상에게만** 합니다. 대상이 시야(70° / 25m) 안에 있고 총구 정면 30° 안이어야 쏩니다.
- 다른 사람은 추격 중 시야 안에서 **움직일 때만** 대상을 가져갑니다. 둘 중 하나면 바뀝니다.
    - 지금 대상보다 3m 넘게 더 가까움
    - 지금 대상을 3초 넘게 못 봄
- 가만히 서 있는 사람은 대상이 되지 않습니다. 대상이 아닌 사람은 멈춰 있으면 안전한 편입니다.
- 다만 **산탄은 대상만 맞는 게 아닙니다.** 쏠 때 총구 30° 안·사거리 안에 있으면 누구든 맞습니다. 대상과 일직선에 서지 마세요.
- **발차기**(즉사)는 대상과 상관없이 닿은 사람 누구에게나 합니다. 조준·장전 중에는 차지 않습니다.
- 같은 사람을 세 번째 조준하면 조준하면서 2.25m/s로 다가옵니다.

## 산탄총

정면 30° 안, 벽이 없어야 맞습니다.

| 거리 | 피해 |
|---|--:|
| 15m 안 | 100 |
| 23m 안 | 40 |
| 30m 안 | 20 |

- 죽이면 **산탄총**(가치 60)과 **산탄 2발**(폐기물 아님, 무게 0)을 떨어뜨립니다. ([폐기물](../scrap/index.md#몬스터특수-폐기물))
- 쏜 산탄총은 **다른 몬스터도 맞힙니다**(피해 2~5, 자기는 빼고). 판정은 플레이어 산탄총과 같습니다. ([산탄총 판정 범위](combat.md#산탄총-판정-범위))
- 총알이 떨어지면 장전합니다. 한 번에 2발씩 넣습니다.
- 주운 산탄총 쓰는 법은 [산탄총](../items/shotgun.md)에 있습니다.

## 침공 레벨

호두까기 인형 파워가 20인 레벨에서는 실내 스폰 마릿수가 +2 됩니다. ([스폰](../moons/spawning.md))
침공은 위성마다 [정해진 던전에서만](../moons/index.md#침공이-일어나는-날) 일어납니다.

## 등장 확률

- **하루 동안**: 그날 한 마리 이상 나올 확률입니다. 마감 첫날(D-3) ~ 마감날(D-0) 범위이며, 마감이 가까울수록 높습니다.
- **한 번 뽑을 때**: 실내 몬스터를 한 마리 뽑을 때 이 몬스터가 나올 확률입니다. (희귀도 × [시간 곡선](#시간대)) 시각에 따라 달라지면 범위로 적었습니다.
- 몬스터를 죽이지 않았다고 보고 계산했습니다. 계산 방법은 [시간대별 기대 스폰](../moons/forecast.md#계산-방법)에 있습니다.
- 표에 없는 위성에는 나오지 않습니다.

| 위성 | 하루 동안 | 하루 동안 (일식) | 한 번 뽑을 때 | 희귀도 |
|---|--:|--:|--:|--:|
| [렌드](../moons/rend.md) | 88% | 89 ~ 90% | 25 ~ 26% | 100 |
| [타이탄](../moons/titan.md) | 85 ~ 86% | 85% | 12 ~ 13% | 71 |
| [아터피스](../moons/artifice.md) | 52 ~ 57% | 56 ~ 57% | 8% | 100 |
| [엠브리온](../moons/embrion.md) | 42 ~ 43% | 41 ~ 42% | 7 ~ 8% | 22 |
| [다인](../moons/dine.md) | 40% | 40% | 6 ~ 7% | 6 |
| [마치](../moons/march.md) | 10% | 10% | 1% | 3 |
| [오펜스](../moons/offense.md) | 8% | 8% | 1% | 2 |
| [애더먼스](../moons/adamance.md) | 6% | 6% | 1% | 2 |
| [익스페리멘테이션](../moons/experimentation.md) | 2% | 2% | 1% 미만 | 1 |
| [어슈어런스](../moons/assurance.md) | 1 ~ 2% | 1 ~ 2% | 1% 미만 | 1 |

### 시각별로 이미 나왔을 확률

그 시각의 스폰 배치까지 한 마리 이상 나왔을 확률입니다. 색이 진할수록 높습니다. (일식 아님, 마감 첫날(D-3) 기준)

| 위성 | 06시 | 08시 | 10시 | 12시 | 14시 | 16시 | 18시 | 20시 | 22시 |
|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| [렌드](../moons/rend.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.14">2%</span> | <span class="lc-heat" style="--p:0.37">14%</span> | <span class="lc-heat" style="--p:0.56">31%</span> | <span class="lc-heat" style="--p:0.72">52%</span> | <span class="lc-heat" style="--p:0.84">70%</span> | <span class="lc-heat" style="--p:0.91">82%</span> | <span class="lc-heat" style="--p:0.93">87%</span> | <span class="lc-heat" style="--p:0.94">88%</span> |
| [타이탄](../moons/titan.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.29">9%</span> | <span class="lc-heat" style="--p:0.52">27%</span> | <span class="lc-heat" style="--p:0.71">51%</span> | <span class="lc-heat" style="--p:0.86">74%</span> | <span class="lc-heat" style="--p:0.92">84%</span> | <span class="lc-heat" style="--p:0.92">85%</span> | <span class="lc-heat" style="--p:0.92">85%</span> | <span class="lc-heat" style="--p:0.92">85%</span> |
| [아터피스](../moons/artifice.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.10">1%</span> | <span class="lc-heat" style="--p:0.20">4%</span> | <span class="lc-heat" style="--p:0.32">10%</span> | <span class="lc-heat" style="--p:0.45">20%</span> | <span class="lc-heat" style="--p:0.58">34%</span> | <span class="lc-heat" style="--p:0.67">44%</span> | <span class="lc-heat" style="--p:0.72">52%</span> |
| [엠브리온](../moons/embrion.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.10">1%</span> | <span class="lc-heat" style="--p:0.36">13%</span> | <span class="lc-heat" style="--p:0.48">23%</span> | <span class="lc-heat" style="--p:0.53">28%</span> | <span class="lc-heat" style="--p:0.58">34%</span> | <span class="lc-heat" style="--p:0.63">40%</span> | <span class="lc-heat" style="--p:0.65">42%</span> | <span class="lc-heat" style="--p:0.65">42%</span> |
| [다인](../moons/dine.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.17">3%</span> | <span class="lc-heat" style="--p:0.21">4%</span> | <span class="lc-heat" style="--p:0.27">7%</span> | <span class="lc-heat" style="--p:0.40">16%</span> | <span class="lc-heat" style="--p:0.56">31%</span> | <span class="lc-heat" style="--p:0.63">39%</span> | <span class="lc-heat" style="--p:0.63">40%</span> | <span class="lc-heat" style="--p:0.63">40%</span> |
| [마치](../moons/march.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.06">1% 미만</span> | <span class="lc-heat" style="--p:0.11">1%</span> | <span class="lc-heat" style="--p:0.17">3%</span> | <span class="lc-heat" style="--p:0.24">6%</span> | <span class="lc-heat" style="--p:0.30">9%</span> | <span class="lc-heat" style="--p:0.32">10%</span> | <span class="lc-heat" style="--p:0.32">10%</span> |
| [오펜스](../moons/offense.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.06">1% 미만</span> | <span class="lc-heat" style="--p:0.12">1%</span> | <span class="lc-heat" style="--p:0.21">4%</span> | <span class="lc-heat" style="--p:0.27">7%</span> | <span class="lc-heat" style="--p:0.28">8%</span> | <span class="lc-heat" style="--p:0.29">8%</span> | <span class="lc-heat" style="--p:0.29">8%</span> |
| [애더먼스](../moons/adamance.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.03">1% 미만</span> | <span class="lc-heat" style="--p:0.04">1% 미만</span> | <span class="lc-heat" style="--p:0.11">1%</span> | <span class="lc-heat" style="--p:0.23">5%</span> | <span class="lc-heat" style="--p:0.24">6%</span> |
| [익스페리멘테이션](../moons/experimentation.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.05">1% 미만</span> | <span class="lc-heat" style="--p:0.09">1%</span> | <span class="lc-heat" style="--p:0.12">2%</span> | <span class="lc-heat" style="--p:0.13">2%</span> | <span class="lc-heat" style="--p:0.13">2%</span> | <span class="lc-heat" style="--p:0.13">2%</span> | <span class="lc-heat" style="--p:0.13">2%</span> |
| [어슈어런스](../moons/assurance.md) | <span class="lc-heat" style="--p:0.03">1% 미만</span> | <span class="lc-heat" style="--p:0.04">1% 미만</span> | <span class="lc-heat" style="--p:0.06">1% 미만</span> | <span class="lc-heat" style="--p:0.08">1%</span> | <span class="lc-heat" style="--p:0.10">1%</span> | <span class="lc-heat" style="--p:0.11">1%</span> | <span class="lc-heat" style="--p:0.12">1%</span> | <span class="lc-heat" style="--p:0.12">1%</span> | <span class="lc-heat" style="--p:0.12">1%</span> |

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
- [무기: 산탄총](combat.md#플레이어-무기)
