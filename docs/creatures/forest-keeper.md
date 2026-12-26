# 숲지기 (Forest Keeper)

**Forest Keeper** · 외부 몬스터

보이는 동안 게이지가 차고, 다 차면 쫓아와 잡아먹습니다.

## 능력치

| 항목 | 값 |
|---|---|
| 체력 (Health) | 38 |
| 공격력 | 즉사 |
| 공격 간격 | — |
| 이동속도 (m/s) | 5 · 추격 최대 7~8 |
| 파워 (Power level) · 최대 | 3 · 3 |
| 섬광탄·잽건 | 통함 |
| [레이더 점](../ship/index.md#몬스터-점-크기) (지름 m) | 2.71 |
| 상태 번호 | 1 추격 |

표 읽는 법은 [생명체](index.md#표-읽는-법)에 있습니다.

## 감지·추격

- **시야**: 50° / 70m (3m 무관). 안개 (Foggy) 날씨에는 최대 30m.
- 보이는 동안 **게이지**가 차고, 1이 되면 추격합니다.
- **초당 증가** = 주시도 × 계수 / (0.21 × 거리)
    - 계수 = 1 + (웅크리지 않으면 +1) + (움직이면 +1)
    - 가까울수록, 서서 움직일수록 빨리 찹니다.
- 안 보이면 초당 0.33씩 줄어듭니다.
- 수풀(Foliage)도 시야를 가립니다.
- **물속**에 잠긴 플레이어는 16m보다 멀면 안 보입니다. 이때 게이지는 초당 0.2씩 줄어듭니다.
- 섬광탄·잽건으로 기절시킨 사람이 쫓던 사람과 다르면, 기절시킨 사람을 쫓습니다.
- **게이지 0.35 ~ 1**: 멈춰서 그 사람을 쳐다봅니다(2초).
    - 쳐다본 시간이 3초를 넘으면 그 사람이 있던 자리로 **조사하러 걸어옵니다.**
- **추격 끝**: 쫓던 사람이 3초 동안 안 보이면 마지막으로 본 곳 주변(폭 25m)을 뒤집니다.
    - 그 뒤 9초 더 못 보면(또는 다 뒤지면) 돌아다닙니다.
- 다 먹은 뒤 시야 50° / 15m 안에 사람이 보이면 계속 쫓고, 아니면 돌아다닙니다.

### 긴장 음악으로 알아채기

숲지기가 내 쪽을 보면 **내가 숲지기를 못 봤어도** 긴장 음악이 납니다(`GiantSeePlayerEffect`).

| 상황 | 들리는 것 |
|---|---|
| 숲지기가 내 쪽을 봄 (정면 45° / 70m, 벽에 안 가림) | 낮은 긴장 음악 |
| 위와 같고 15m 안 | 음악이 커지고 **심장 소리**가 남 |
| 나를 쫓는 중 | 모든 긴장 음악이 계속 커짐 |

- 밖에서 아무것도 안 보이는데 낮은 음악이 이어지면, 웅크리거나 벽·바위 뒤로 피하세요.
- 음악 판정은 **수풀과 안개를 보지 않습니다.** 수풀에 가렸거나 안개 낀 날 30m보다 멀면, 음악이 나도 실제로는 들키지 않은 것입니다.
- 함선 안에서는 쫓기는 중일 때만 납니다.
- 음악이 커지는 단계는 [공포와 긴장 음악](../player/index.md#공포와-긴장-음악)에 있습니다.
- 코드로 확인했고, 게임 안에서는 확인하지 않았습니다.

## 돌아다니기

- 평소 5m/s로 돌아다닙니다.
- 노드에 닿을 때 마지막으로 멈춘 지 12초가 넘었으면 3~12초 멈춰서 트인 쪽을 둘러봅니다.
- 함선 30m 안에서 추격이 끝나면 함선에서 가장 먼 노드 쪽부터 돌아다닙니다.

## 여러 명일 때

- 게이지는 **사람마다 따로** 있습니다. 게이지가 1이 된 사람(여럿이면 가장 높은 사람)을 쫓습니다.
- **여럿이 같이 보이면 게이지가 더 빨리 찹니다.**
    - 코드에서 계수가 사람마다 초기화되지 않아, 앞번호 사람의 몫이 뒷번호 사람에게 더해집니다.
    - 예: 둘 다 서서 움직이면 앞번호는 ×3, 뒷번호는 ×5
- 추격 중에는 보이는 사람 중 **가장 가까운 사람**의 게이지가 0.35를 넘으면 그 사람으로 바꿉니다.
    - 바꾼 뒤 2초는 다시 안 바꿉니다.

## 잡아먹기

- 쫓는 중에 닿으면 잡습니다. 쫓기 전(상태 0)에 닿으면 그 사람을 먼저 쫓기 시작합니다.
- 잡힌 뒤 약 **4.6초** 뒤에 죽습니다. **시체 (Body)가 남지 않습니다.**
- 그 사이에 숲지기를 **기절시키거나 죽이면** 풀려납니다.
- 그 사이에 **순간이동기 (Teleporter)**로 데려와도 풀려납니다. ([순간이동되는 순간](../ship/index.md#순간이동되는-순간))
- **판정**은 두 개입니다. ([판정 크기](combat.md#몬스터별-판정-크기))
    - 몸통 캡슐: 반지름 2.07m, 높이 약 6.4m
    - 오른손 상자: 약 0.55 × 2.45 × 1.34m. 손 애니메이션을 따라 움직입니다.
    - 손 판정은 무기에도 맞습니다. 손을 삽으로 때려도 체력이 깎입니다.
- **벽 검사**: 판정이 닿아도 선이 막히면 잡지 않습니다.
    - 선 = 숲지기 가슴 높이(발밑 6.08m)에서 내 쪽으로 1.7m 나온 곳부터 내 머리 높이(발밑 1.5m)까지
    - 벽·지형·구조물에 막히면 잡지 않습니다.
- **함선 안**: 손이 닿아도 위의 벽 검사 선이 함선 구조물에 막히면 잡지 않습니다. 함선 안에서 손이 닿았는데 안 잡히는 건 이 때문입니다.
    - 숲지기에게는 개와 달리 "문 닫힌 함선" 검사가 따로 없습니다. 선이 뚫려 있으면 함선 안에서도 잡힙니다.
    - 함선이 착륙하기 전이거나 떠나는 중이면 함선 안 사람은 아예 잡지 않습니다.
- **크루저**에 탄 사람은 적재함 뒷문이 닫혀 있으면 잡지 못합니다.

## 불타기 (폭발)

지뢰 (Landmine)·벼락 (Lightning)·운석 (Meteor)·[올드 버드](old-bird.md) 미사일 같은 **폭발**에 4.5m 안에서 맞으면 불이 붙습니다(상태 2).

- 가장 먼 곳으로 달아납니다. 점점 빨라져 최대 8m/s까지 갑니다.
- 불붙은 동안에는 사람을 잡지 않습니다. 잡고 있던 사람도 놓습니다.
- **10초 뒤 죽습니다.** 폭발 피해(6)는 따로 들어갑니다.

## 죽을 때

- 쓰러지는 몸에 깔리면 **즉사**합니다(앞쪽 3.9m, 폭 2.7m 범위).

## 다른 몬스터

- [개코 매](baboon-hawk.md) 같은 몬스터가 매기는 위협도는 **18**입니다. 가시성은 움직일 때 1, 서 있을 때 0.75입니다.

## 알아 둘 것

- 추격이 끝나도 `targetPlayer`를 비우지 않습니다. 실제 추격 여부는 상태 번호나 `chasingPlayer`를 보세요.
- 무너지는 다리에 올라서면 초당 내구도를 1/4.25씩 깎습니다. ([시설 구조물](../environment/facility.md#무너지는-다리))
- 소리 이벤트를 내지 않습니다. 소리도 듣지 않습니다(목소리 감지 코드가 있지만 부르는 곳이 없음).

## 함선 지붕

지붕 위 사람은 "함선 바닥 위"지만 "함선 안"은 아닙니다. ([함선 지붕](../ship/index.md#함선-지붕))

- **지붕에 못 올라옵니다.** 걸을 수 있는 영역에 사다리 링크(영역 7)가 없습니다.
- 그래도 지붕 위 사람을 **잡습니다.** 함선 안이 아니라서 시야에서도 빠지지 않습니다.
- 몸통 판정이 땅에서 약 6.4m까지라 지붕(함선 바닥보다 약 5~6m 위) 가장자리에 닿습니다. 손 판정은 애니메이션을 따라 더 높이 움직입니다.
- 벽 검사 선(숲지기 가슴 높이 6.08m에서 시작)이 지붕 구조물에 막히지 않아야 잡습니다. 가장자리에서 멀어질수록 막히기 쉽습니다.

## 등장 확률

- **하루 동안**: 그날 한 마리 이상 나올 확률입니다. 마감 첫날(D-3) ~ 마감날(D-0) 범위이며, 마감이 가까울수록 높습니다.
- **한 번 뽑을 때**: 외부 몬스터를 한 마리 뽑을 때 이 몬스터가 나올 확률입니다. (희귀도 × [시간 곡선](#시간대)) 시각에 따라 달라지면 범위로 적었습니다.
- 몬스터를 죽이지 않았다고 보고 계산했습니다. 계산 방법은 [시간대별 기대 스폰](../moons/forecast.md#계산-방법)에 있습니다.
- 표에 없는 위성에는 나오지 않습니다.

| 위성 | 하루 동안 | 하루 동안 (일식) | 한 번 뽑을 때 | 희귀도 |
|---|--:|--:|--:|--:|
| [다인](../moons/dine.md) | 99 ~ 100% | 99% | 71 ~ 77% | 100 |
| [마치](../moons/march.md) | 84 ~ 91% | 91% | 27 ~ 35% | 64 |
| [아터피스](../moons/artifice.md) | 76 ~ 77% | 85 ~ 86% | 22 ~ 32% | 23 |
| [보우](../moons/vow.md) | 70% | 67 ~ 68% | 33 ~ 44% | 100 |
| [렌드](../moons/rend.md) | 63 ~ 69% | 59 ~ 60% | 37 ~ 45% | 60 |
| [타이탄](../moons/titan.md) | 57 ~ 58% | 50 ~ 51% | 21 ~ 27% | 32 |
| [애더먼스](../moons/adamance.md) | 48 ~ 58% | 72% | 11 ~ 15% | 14 |
| [엠브리온](../moons/embrion.md) | 42 ~ 51% | 72 ~ 73% | 2 ~ 6% | 3 |
| [오펜스](../moons/offense.md) | 14 ~ 16% | 11 ~ 12% | 3 ~ 4% | 9 |
| [어슈어런스](../moons/assurance.md) | 1 ~ 2% | 1% | 0 ~ 1% | 1 |
| [익스페리멘테이션](../moons/experimentation.md) | 1 ~ 2% | 2% | 0 ~ 1% | 1 |

### 시각별로 이미 나왔을 확률

그 시각의 스폰 배치까지 한 마리 이상 나왔을 확률입니다. 색이 진할수록 높습니다. (일식 아님, 마감 첫날(D-3) 기준)

| 위성 | 08시 | 10시 | 12시 | 14시 | 16시 | 18시 | 20시 | 22시 |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| [다인](../moons/dine.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.39">15%</span> | <span class="lc-heat" style="--p:0.67">44%</span> | <span class="lc-heat" style="--p:0.92">85%</span> | <span class="lc-heat" style="--p:1.00">100%</span> |
| [마치](../moons/march.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.26">7%</span> | <span class="lc-heat" style="--p:0.57">32%</span> | <span class="lc-heat" style="--p:0.80">65%</span> | <span class="lc-heat" style="--p:0.91">84%</span> |
| [아터피스](../moons/artifice.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.23">6%</span> | <span class="lc-heat" style="--p:0.57">32%</span> | <span class="lc-heat" style="--p:0.78">61%</span> | <span class="lc-heat" style="--p:0.86">74%</span> | <span class="lc-heat" style="--p:0.87">76%</span> | <span class="lc-heat" style="--p:0.87">76%</span> |
| [보우](../moons/vow.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.27">7%</span> | <span class="lc-heat" style="--p:0.52">28%</span> | <span class="lc-heat" style="--p:0.71">51%</span> | <span class="lc-heat" style="--p:0.79">62%</span> | <span class="lc-heat" style="--p:0.83">70%</span> |
| [렌드](../moons/rend.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.29">9%</span> | <span class="lc-heat" style="--p:0.40">16%</span> | <span class="lc-heat" style="--p:0.49">24%</span> | <span class="lc-heat" style="--p:0.63">39%</span> | <span class="lc-heat" style="--p:0.79">63%</span> |
| [타이탄](../moons/titan.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.22">5%</span> | <span class="lc-heat" style="--p:0.43">18%</span> | <span class="lc-heat" style="--p:0.61">38%</span> | <span class="lc-heat" style="--p:0.72">52%</span> | <span class="lc-heat" style="--p:0.75">57%</span> |
| [애더먼스](../moons/adamance.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.18">3%</span> | <span class="lc-heat" style="--p:0.33">11%</span> | <span class="lc-heat" style="--p:0.51">26%</span> | <span class="lc-heat" style="--p:0.70">48%</span> |
| [엠브리온](../moons/embrion.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.14">2%</span> | <span class="lc-heat" style="--p:0.36">13%</span> | <span class="lc-heat" style="--p:0.54">29%</span> | <span class="lc-heat" style="--p:0.63">40%</span> | <span class="lc-heat" style="--p:0.64">42%</span> |
| [오펜스](../moons/offense.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.09">1%</span> | <span class="lc-heat" style="--p:0.19">4%</span> | <span class="lc-heat" style="--p:0.24">6%</span> | <span class="lc-heat" style="--p:0.31">10%</span> | <span class="lc-heat" style="--p:0.37">14%</span> |
| [어슈어런스](../moons/assurance.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.03">1% 미만</span> | <span class="lc-heat" style="--p:0.04">1% 미만</span> | <span class="lc-heat" style="--p:0.04">1% 미만</span> | <span class="lc-heat" style="--p:0.08">1%</span> | <span class="lc-heat" style="--p:0.11">1%</span> |
| [익스페리멘테이션](../moons/experimentation.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.03">1% 미만</span> | <span class="lc-heat" style="--p:0.06">1% 미만</span> | <span class="lc-heat" style="--p:0.10">1%</span> |

시각은 스폰 배치의 곡선 시각이라 실제로 나오는 시각과 조금 다릅니다. ([그래프 읽는 법](../moons/forecast.md#그래프-읽는-법))

## 시간대

그 시각에 희귀도가 몇 %로 적용되는지입니다. (100% = 그대로, 0% = 안 나옴) 자세한 설명은 [생명체](index.md#시간대)에 있습니다.

이른 시간에는 **49%**로 낮고, 늦을수록 올라갑니다.

<svg class="lc-curve" viewBox="0 0 560 210" role="img" aria-label="시간 곡선: 6시 49%, 8시 73%, 10시 100%, 12시 100%, 14시 100%, 16시 100%, 18시 100%, 20시 100%, 22시 100%"><line class="lc-curve__grid" x1="46" x2="544" y1="176.0" y2="176.0"/><text class="lc-curve__tick" x="40" y="180.0" text-anchor="end">0%</text><line class="lc-curve__grid" x1="46" x2="544" y1="95.0" y2="95.0"/><text class="lc-curve__tick" x="40" y="99.0" text-anchor="end">50%</text><line class="lc-curve__base" x1="46" x2="544" y1="14.0" y2="14.0"/><text class="lc-curve__tick" x="40" y="18.0" text-anchor="end">100%</text><text class="lc-curve__tick" x="46.0" y="198" text-anchor="middle">06시</text><text class="lc-curve__tick" x="108.2" y="198" text-anchor="middle">08시</text><text class="lc-curve__tick" x="170.5" y="198" text-anchor="middle">10시</text><text class="lc-curve__tick" x="232.8" y="198" text-anchor="middle">12시</text><text class="lc-curve__tick" x="295.0" y="198" text-anchor="middle">14시</text><text class="lc-curve__tick" x="357.2" y="198" text-anchor="middle">16시</text><text class="lc-curve__tick" x="419.5" y="198" text-anchor="middle">18시</text><text class="lc-curve__tick" x="481.8" y="198" text-anchor="middle">20시</text><text class="lc-curve__tick" x="544.0" y="198" text-anchor="middle">22시</text><polyline class="lc-curve__line" points="46.0,96.6 108.2,57.7 170.5,14.0 232.8,14.0 295.0,14.0 357.2,14.0 419.5,14.0 481.8,14.0 544.0,14.0"/><g class="lc-curve__pt"><title>06시: 49%</title><circle class="lc-curve__hit" cx="46.0" cy="96.6" r="11"/><circle class="lc-curve__dot" cx="46.0" cy="96.6" r="4"/></g><g class="lc-curve__pt"><title>08시: 73%</title><circle class="lc-curve__hit" cx="108.2" cy="57.7" r="11"/><circle class="lc-curve__dot" cx="108.2" cy="57.7" r="4"/></g><g class="lc-curve__pt"><title>10시: 100%</title><circle class="lc-curve__hit" cx="170.5" cy="14.0" r="11"/><circle class="lc-curve__dot" cx="170.5" cy="14.0" r="4"/></g><g class="lc-curve__pt"><title>12시: 100%</title><circle class="lc-curve__hit" cx="232.8" cy="14.0" r="11"/><circle class="lc-curve__dot" cx="232.8" cy="14.0" r="4"/></g><g class="lc-curve__pt"><title>14시: 100%</title><circle class="lc-curve__hit" cx="295.0" cy="14.0" r="11"/><circle class="lc-curve__dot" cx="295.0" cy="14.0" r="4"/></g><g class="lc-curve__pt"><title>16시: 100%</title><circle class="lc-curve__hit" cx="357.2" cy="14.0" r="11"/><circle class="lc-curve__dot" cx="357.2" cy="14.0" r="4"/></g><g class="lc-curve__pt"><title>18시: 100%</title><circle class="lc-curve__hit" cx="419.5" cy="14.0" r="11"/><circle class="lc-curve__dot" cx="419.5" cy="14.0" r="4"/></g><g class="lc-curve__pt"><title>20시: 100%</title><circle class="lc-curve__hit" cx="481.8" cy="14.0" r="11"/><circle class="lc-curve__dot" cx="481.8" cy="14.0" r="4"/></g><g class="lc-curve__pt"><title>22시: 100%</title><circle class="lc-curve__hit" cx="544.0" cy="14.0" r="11"/><circle class="lc-curve__dot" cx="544.0" cy="14.0" r="4"/></g></svg>

??? note "시각별 값"

    | 06시 | 08시 | 10시 | 12시 | 14시 | 16시 | 18시 | 20시 | 22시 |
    |--:|--:|--:|--:|--:|--:|--:|--:|--:|
    | 49% | 73% | 100% | 100% | 100% | 100% | 100% | 100% | 100% |

## 관련 문서

- [생명체 전체 비교](index.md)
- [감지·추격](detection.md)
- [체력·공격·상태](combat.md)
