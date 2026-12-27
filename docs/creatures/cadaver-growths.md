# 시체 증식종 (Cadaver Growths)

**Cadaver Growths** · 실내 몬스터

방을 따라 퍼지며, 식물이 있는 방 안의 플레이어를 감염시키는 식물입니다. 움직이지 않습니다.

일반 실내 몬스터라 그날이 끝나면 사라집니다. [은폐 수풀](../environment/vain-shroud.md)과 달리 세이브에 남지 않아, 다음에 같은 위성에 가도 이어서 퍼지지 않습니다.

## 능력치

| 항목 | 값 |
|---|---|
| 체력 (Health) | 불가 |
| 공격력 | 감염 |
| 공격 간격 | — |
| 이동속도 (m/s) | 0 (고정) |
| 파워 (Power level) · 최대 | 2 · 1 |
| 섬광탄·잽건 | **안 통함** |
| [레이더 점](../ship/index.md#몬스터-점-크기) (지름 m) | 없음 |

표 읽는 법은 [생명체](index.md#표-읽는-법)에 있습니다.

## 퍼지기

- 감염된 방(타일)에서 문으로 이어진 옆 방으로 퍼집니다.
- **퍼지는 속도**
    - 성장 간격 = 하루 시간 곡선(`growthIntervalCurveOverDay`) × 8초, 0.25~12초 사이
        - 8초는 에셋 값(`GrowthInterval`)입니다. 코드 기본값은 3입니다.
    - 간격마다 감염된 방들을 차례로 돌며 **80%** 확률(에셋 `GrowthChancePerInterval`)로 식물을 하나씩 키웁니다.
    - 방 하나에 식물은 최대 40개(에셋 `TileCapacity`)입니다. 방이 아닌 타일(복도 등)은 1/4인 10개입니다.
    - **성장 폭발**: 약 25초마다 4초 동안 간격이 0.15초로 짧아집니다.
        - 하루의 20%가 지나기 전에는 폭발 주기가 1.5배 깁니다.
- [제초제](../items/weed-killer.md)로 식물을 하나씩 없앨 수 있습니다. 방의 식물을 **모두** 없애면
    - 그 방은 **45초** 동안 다시 퍼지지 않습니다. 그 뒤에는 다시 퍼질 수 있습니다.
    - 다음 성장이 2초 늦어집니다(최대 8초까지 쌓임).

### 처음 자라는 곳

첫 식물은 항상 **본 경로**(정문에서 끝 방까지 이어지는 길) 위에 납니다. 곁가지에서 시작하지 않습니다(`GetRandomTileToStart`).

| 확률 | 처음 자라는 곳 |
|--:|---|
| 70% | 본 경로의 **방** 중 하나 (광산은 동굴). 맨 끝 방은 빼고 |
| 30% | 본 경로 **앞쪽 절반**의 복도 (광산은 터널) |

- [애더먼스](../moons/adamance.md)가 광산이나 저택이면 **항상** 방이나 동굴에서 시작합니다. 공장이면 36%가 앞쪽 복도입니다. ([함께 정해지는 값](../moons/index.md#함께-정해지는-값))
- 본 경로에 나므로, 정문에서 깊이 들어갈수록 지나가게 될 가능성이 큽니다.
- 코드와 에셋으로 확인했고, 게임 안에서는 확인하지 않았습니다.

## 감염

- 식물이 있는 방(타일) **안에 있을 때만** 감염됩니다. 1초마다 확률을 판정합니다.
- **확률(%)** = Lerp(2, 16, 10m 안 식물 수 / 40) × 0.17 × 아래 배율
    - 0.17은 프리팹 값(`ChanceToInfectMultiplier`)입니다. 코드 기본값은 0.25입니다.

| 조건 | 배율 |
|---|---|
| 가장 가까운 식물까지 거리 | 0m ×3 → 10m 이상 ×0.015 |
| 7m 안에 감염된 팀원 | 0m ×2 → 7m ×1 |
| 이미 감염된 사람 비율 | 0% ×1 → 전원 ×0.75 |
| 체력 100 | ×0.75 |
| 체력 60 이하 | ×1.2 |
| 치명상 | ×1.5 |

- **공기 필터**: 확률이 1.9% 이상인 판정이 이어지면 1초씩 쌓입니다.
    - 혼자면 7초, 여럿이면 4초를 넘겨야 감염될 수 있습니다. 이 값은 줄지 않습니다.
- 감염되면 60%는 중증(`severe`)이고, 중증이거나 40% 확률로 포자를 뿜습니다.
- 감염 진행·치료 수치는 [시체 증식](cadaver.md)에 있습니다.

## 감염이 끝나면

- 감염 **35% 초과**에서 죽으면 시체 (Body) 대신 [시체꽃](cadaver-bloom.md)이 생깁니다(`bloomOnDeath`). 혼자 플레이에서는 생기지 않습니다.
- 감염 **100%**가 되면 발아가 시작되고, 끝까지 가면 터져 죽습니다.
- 터지면 [시체꽃](cadaver-bloom.md)이 생깁니다.
- 감염 중에는 이동속도 ×0.75입니다. ([플레이어](../player/index.md#포자-감염-시체-증식))

## 애더먼스에서는 매일 나옴

[애더먼스](../moons/adamance.md)에서는 실내에 처음 나오는 몬스터가 **항상 시체 증식종**이고, 늦어도 **08시쯤** 나옵니다.

- 이유는 [몬스터 스폰](../moons/spawning.md#애더먼스의-첫-몬스터는-정해져-있음)에 있습니다. 코드와 에셋으로 확인했고, 게임 안에서는 확인하지 않았습니다.
- 최대 1마리라 하루에 더 나오지는 않습니다.
- 일찍 나오는 만큼 퍼질 시간이 깁니다. [제초제](../items/weed-killer.md)를 챙기거나, 늦기 전에 나오는 것이 좋습니다.

## 등장 확률

- **하루 동안**: 그날 한 마리 이상 나올 확률입니다. 마감 첫날(D-3) ~ 마감날(D-0) 범위이며, 마감이 가까울수록 높습니다.
- **한 번 뽑을 때**: 실내 몬스터를 한 마리 뽑을 때 이 몬스터가 나올 확률입니다. (희귀도 × [시간 곡선](#시간대)) 시각에 따라 달라지면 범위로 적었습니다.
- 몬스터를 죽이지 않았다고 보고 계산했습니다. 계산 방법은 [시간대별 기대 스폰](../moons/forecast.md#계산-방법)에 있습니다.
- 표에 없는 위성에는 나오지 않습니다.

| 위성 | 하루 동안 | 하루 동안 (일식) | 한 번 뽑을 때 | 희귀도 |
|---|--:|--:|--:|--:|
| [애더먼스](../moons/adamance.md) | 100% | 100% | 첫 마리로 항상 | 200 |
| [다인](../moons/dine.md) | 54 ~ 55% | 58% | 7 ~ 13% | 12 |
| [아터피스](../moons/artifice.md) | 17 ~ 20% | 23 ~ 24% | 2 ~ 3% | 34 |
| [렌드](../moons/rend.md) | 8% | 10% | 1 ~ 2% | 6 |

### 시각별로 이미 나왔을 확률

그 시각의 스폰 배치까지 한 마리 이상 나왔을 확률입니다. 색이 진할수록 높습니다. (일식 아님, 마감 첫날(D-3) 기준)

| 위성 | 06시 | 08시 | 10시 | 12시 | 14시 | 16시 | 18시 | 20시 | 22시 |
|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| [애더먼스](../moons/adamance.md) | <span class="lc-heat" style="--p:1.00">100%</span> | <span class="lc-heat" style="--p:1.00">100%</span> | <span class="lc-heat" style="--p:1.00">100%</span> | <span class="lc-heat" style="--p:1.00">100%</span> | <span class="lc-heat" style="--p:1.00">100%</span> | <span class="lc-heat" style="--p:1.00">100%</span> | <span class="lc-heat" style="--p:1.00">100%</span> | <span class="lc-heat" style="--p:1.00">100%</span> | <span class="lc-heat" style="--p:1.00">100%</span> |
| [다인](../moons/dine.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.25">6%</span> | <span class="lc-heat" style="--p:0.30">9%</span> | <span class="lc-heat" style="--p:0.38">14%</span> | <span class="lc-heat" style="--p:0.52">27%</span> | <span class="lc-heat" style="--p:0.67">45%</span> | <span class="lc-heat" style="--p:0.73">53%</span> | <span class="lc-heat" style="--p:0.73">54%</span> | <span class="lc-heat" style="--p:0.73">54%</span> |
| [아터피스](../moons/artifice.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.07">0%</span> | <span class="lc-heat" style="--p:0.13">2%</span> | <span class="lc-heat" style="--p:0.19">4%</span> | <span class="lc-heat" style="--p:0.28">8%</span> | <span class="lc-heat" style="--p:0.35">12%</span> | <span class="lc-heat" style="--p:0.39">16%</span> | <span class="lc-heat" style="--p:0.41">17%</span> |
| [렌드](../moons/rend.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.03">1% 미만</span> | <span class="lc-heat" style="--p:0.10">1%</span> | <span class="lc-heat" style="--p:0.14">2%</span> | <span class="lc-heat" style="--p:0.19">4%</span> | <span class="lc-heat" style="--p:0.24">6%</span> | <span class="lc-heat" style="--p:0.27">7%</span> | <span class="lc-heat" style="--p:0.28">8%</span> | <span class="lc-heat" style="--p:0.28">8%</span> |

시각은 스폰 배치의 곡선 시각이라 실제로 나오는 시각과 조금 다릅니다. ([그래프 읽는 법](../moons/forecast.md#그래프-읽는-법))

## 시간대

그 시각에 희귀도가 몇 %로 적용되는지입니다. (100% = 그대로, 0% = 안 나옴) 자세한 설명은 [생명체](index.md#시간대)에 있습니다.

늦을수록 낮아져 22시에는 **57%**입니다.

<svg class="lc-curve" viewBox="0 0 560 210" role="img" aria-label="시간 곡선: 6시 100%, 8시 100%, 10시 100%, 12시 99%, 14시 97%, 16시 93%, 18시 87%, 20시 77%, 22시 57%"><line class="lc-curve__grid" x1="46" x2="544" y1="176.0" y2="176.0"/><text class="lc-curve__tick" x="40" y="180.0" text-anchor="end">0%</text><line class="lc-curve__grid" x1="46" x2="544" y1="95.0" y2="95.0"/><text class="lc-curve__tick" x="40" y="99.0" text-anchor="end">50%</text><line class="lc-curve__base" x1="46" x2="544" y1="14.0" y2="14.0"/><text class="lc-curve__tick" x="40" y="18.0" text-anchor="end">100%</text><text class="lc-curve__tick" x="46.0" y="198" text-anchor="middle">06시</text><text class="lc-curve__tick" x="108.2" y="198" text-anchor="middle">08시</text><text class="lc-curve__tick" x="170.5" y="198" text-anchor="middle">10시</text><text class="lc-curve__tick" x="232.8" y="198" text-anchor="middle">12시</text><text class="lc-curve__tick" x="295.0" y="198" text-anchor="middle">14시</text><text class="lc-curve__tick" x="357.2" y="198" text-anchor="middle">16시</text><text class="lc-curve__tick" x="419.5" y="198" text-anchor="middle">18시</text><text class="lc-curve__tick" x="481.8" y="198" text-anchor="middle">20시</text><text class="lc-curve__tick" x="544.0" y="198" text-anchor="middle">22시</text><polyline class="lc-curve__line" points="46.0,14.0 108.2,14.0 170.5,14.0 232.8,15.6 295.0,18.9 357.2,25.3 419.5,35.1 481.8,51.3 544.0,83.7"/><g class="lc-curve__pt"><title>06시: 100%</title><circle class="lc-curve__hit" cx="46.0" cy="14.0" r="11"/><circle class="lc-curve__dot" cx="46.0" cy="14.0" r="4"/></g><g class="lc-curve__pt"><title>08시: 100%</title><circle class="lc-curve__hit" cx="108.2" cy="14.0" r="11"/><circle class="lc-curve__dot" cx="108.2" cy="14.0" r="4"/></g><g class="lc-curve__pt"><title>10시: 100%</title><circle class="lc-curve__hit" cx="170.5" cy="14.0" r="11"/><circle class="lc-curve__dot" cx="170.5" cy="14.0" r="4"/></g><g class="lc-curve__pt"><title>12시: 99%</title><circle class="lc-curve__hit" cx="232.8" cy="15.6" r="11"/><circle class="lc-curve__dot" cx="232.8" cy="15.6" r="4"/></g><g class="lc-curve__pt"><title>14시: 97%</title><circle class="lc-curve__hit" cx="295.0" cy="18.9" r="11"/><circle class="lc-curve__dot" cx="295.0" cy="18.9" r="4"/></g><g class="lc-curve__pt"><title>16시: 93%</title><circle class="lc-curve__hit" cx="357.2" cy="25.3" r="11"/><circle class="lc-curve__dot" cx="357.2" cy="25.3" r="4"/></g><g class="lc-curve__pt"><title>18시: 87%</title><circle class="lc-curve__hit" cx="419.5" cy="35.1" r="11"/><circle class="lc-curve__dot" cx="419.5" cy="35.1" r="4"/></g><g class="lc-curve__pt"><title>20시: 77%</title><circle class="lc-curve__hit" cx="481.8" cy="51.3" r="11"/><circle class="lc-curve__dot" cx="481.8" cy="51.3" r="4"/></g><g class="lc-curve__pt"><title>22시: 57%</title><circle class="lc-curve__hit" cx="544.0" cy="83.7" r="11"/><circle class="lc-curve__dot" cx="544.0" cy="83.7" r="4"/></g></svg>

??? note "시각별 값"

    | 06시 | 08시 | 10시 | 12시 | 14시 | 16시 | 18시 | 20시 | 22시 |
    |--:|--:|--:|--:|--:|--:|--:|--:|--:|
    | 100% | 100% | 100% | 99% | 97% | 93% | 87% | 77% | 57% |

## 관련 문서

- [생명체 전체 비교](index.md)
- [감지·추격](detection.md)
- [체력·공격·상태](combat.md)
- [시체 증식 (감염·치료)](cadaver.md)
