# 유령 소녀 (Ghost Girl)

**Ghost Girl** · 실내 몬스터

한 명만 홀립니다. 그 사람에게만 보이고, 여러 번 보면 쫓아옵니다.

## 능력치

| 항목 | 값 |
|---|---|
| 체력 (Health) | 불가 |
| 공격력 | 즉사 |
| 공격 간격 | — |
| 이동속도 (m/s) | 5.25 |
| 파워 (Power level) · 최대 | 2 · 1 |
| 섬광탄·잽건 | **안 통함** |
| [레이더 점](../ship/index.md#몬스터-점-크기) (지름 m) | 없음 |

표 읽는 법은 [생명체](index.md#표-읽는-법)에 있습니다.

## 감지·추격

- 홀린 한 사람에게만 보이고, 그 사람만 노립니다.

### 나타나기

- **20초**마다 나타날 자리를 찾습니다(에셋 `hauntInterval`). 자리를 못 찾으면 4초마다 다시 찾습니다.
- 자리는 홀린 사람과 **벽 없이 이어져 있지만 그 사람 시야(80°) 밖**인 노드입니다. 그래서 대개 뒤나 옆에 나타납니다.
    - 홀린 사람이 시설 안이면 실내 노드, 함선 바닥 위(`isInElevator`)면 바깥 노드에 나타납니다.
    - 그 밖의 바깥(함선 밖)에 있으면 나타나지 않습니다.
- 한 번 나타나면 **15초**(함선일 때는 25초) 동안 그 자리에서 홀린 사람을 쳐다봅니다.
    - 홀린 사람이 보고 있으면 시간이 1.25배, 벽에 가려 있으면 3배 빨리 지나갑니다.
    - 시간이 다 되면 시야 밖으로 걸어가 사라집니다.
- 쳐다보는 중에 **누구든 몸에 닿으면** 조명이 깜박이며 사라집니다.
- **추격 확률**

| 조건 (나타날 때마다 판정) | 추격 |
|---|---|
| 처음 본 순간, 본 횟수가 3 이상 (나타날 때마다 3 또는 4 중 무작위) | 85% |
| 처음 본 순간, 나타난 횟수가 본 횟수보다 3 이상 많음 | 85% |
| 7m 안으로 다가감, 본 횟수 1 이하 | 25% 확률로 사라짐 |
| 5m 안으로 다가감, 본 횟수 2 이상 | 65% (아니면 사라짐) |

- **추격 시간**(`chaseTimer`): 20초
- **끝**: 50m 멀어지면 끝납니다.
- **순간이동**: 쫓는 동안 5초마다, 홀린 사람이 소녀를 보고 있지 않으면(70°) 그 사람 주변의 시야 밖 노드로 순간이동합니다.
    - 그래서 등을 보이고 달리면 앞에 나타날 수 있습니다.
- 본 횟수(`timesSeenByPlayer`)는 홀린 사람 화면에서만 의미 있는 값입니다.

## 여러 명일 때

홀릴 사람은 나타날 때 **가중치 뽑기**로 정합니다. 접속한 사람마다 기본 80에 아래를 더합니다.

| 조건 | 가중치 |
|---|--:|
| 정신 불안 (Insanity) 수치(`insanityLevel`)가 가장 높은 사람 (1을 넘을 때) | +50 |
| 가장 많이 두리번거린 사람 (결과 화면 "가장 편집증적인 직원" 기준) | +30 |
| 치명상을 입은 적이 없음 | +10 |
| 가치 150 넘는 폐기물 (Scrap)을 들고 있음 | +30 |

- 홀린 사람이 나가면(죽거나 접속을 끊으면) 남은 사람 중에서 다시 뽑습니다.
- 다른 사람에게는 보이지 않고, 홀린 사람 말고는 죽이지 않습니다.
- 조명과 손전등 깜박임은 다른 사람에게도 보입니다. ([조명 깜박임](#불-끄기))

## 조명 깜박임 {#불-끄기}

유령 소녀는 시설 조명과 **손전등을 깜박이게** 합니다. 시설 안에서 든 손전등은 [약 0.5초 동안 꺼집니다](../items/flashlight.md#깜빡임과-꺼짐).

| 때 | 깜박임이 보이는 사람 |
|---|---|
| 쫓기 시작할 때 | 홀린 사람을 **뺀** 모두 |
| 쳐다보다가 **그 자리에서** 사라질 때 | 모두 |

- 그 자리에서 사라지는 경우는 세 가지입니다. 걸어가서 사라질 때는 깜박이지 않습니다.
    - 누가 몸에 닿음
    - 홀린 사람이 5m 안으로 다가갔는데 쫓지 않음
    - 근처에 시야를 피해 숨을 곳이 없음
- **손전등까지 깜박이는 원인은 유령 소녀뿐입니다.** 장치 (Apparatus)를 뽑거나 차단기 (Breaker box)를 잽건으로 쏘면 시설 조명만 깜박입니다.
    - 그래서 조명과 손전등이 같이 깜박이면 누군가 홀렸고, 방금 추격이 시작됐거나 소녀가 사라졌다는 뜻입니다.
- **차단기는 내리지 않습니다.** 정전이 되면 원인은 [다른 것](../environment/facility.md#꺼지는-경우)입니다.

!!! note "차단기를 내리는 코드가 있지만 쓰이지 않음"
    두 번째 추격부터 65% 확률로 "차단기 내리기"(`FlipLightsBreakerServerRpc`)를 부릅니다.
    그런데 이 함수는 차단기를 내리는 함수(`FlipLightsBreakerClientRpc`)가 아니라 깜박이는 함수(`MessWithLightsClientRpc`)를 부릅니다. 그래서 결과는 나머지 35%와 같습니다.
    코드로 확인했고, 게임 안에서는 확인하지 않았습니다.

## 스폰 난수를 초기화함

- 유령 소녀가 나오면(`DressGirlAI.Start`) 스폰 난수를 다시 만듭니다.
- 그래서 유령 소녀가 나온 뒤의 스폰 배치는 원래 순서와 달라집니다. ([스폰](../moons/spawning.md#유령-소녀가-난수를-초기화함))

## 등장 확률

- **하루 동안**: 그날 한 마리 이상 나올 확률입니다. 마감 첫날(D-3) ~ 마감날(D-0) 범위이며, 마감이 가까울수록 높습니다.
- **한 번 뽑을 때**: 실내 몬스터를 한 마리 뽑을 때 이 몬스터가 나올 확률입니다. (희귀도 × [시간 곡선](#시간대)) 시각에 따라 달라지면 범위로 적었습니다.
- 몬스터를 죽이지 않았다고 보고 계산했습니다. 계산 방법은 [시간대별 기대 스폰](../moons/forecast.md#계산-방법)에 있습니다.
- 표에 없는 위성에는 나오지 않습니다.

| 위성 | 하루 동안 | 하루 동안 (일식) | 한 번 뽑을 때 | 희귀도 |
|---|--:|--:|--:|--:|
| [타이탄](../moons/titan.md) | 32% | 32 ~ 33% | 3% | 17 |
| [렌드](../moons/rend.md) | 29% | 30% | 5% | 20 |
| [아터피스](../moons/artifice.md) | 21 ~ 23% | 23% | 3% | 35 |
| [다인](../moons/dine.md) | 17 ~ 18% | 13% | 2 ~ 4% | 3 |
| [애더먼스](../moons/adamance.md) | 2 ~ 3% | 1% | 1% 미만 | 1 |
| [익스페리멘테이션](../moons/experimentation.md) | 1% | 1% 미만 | 1% 미만 | 1 |
| [어슈어런스](../moons/assurance.md) | 1% | 1% 미만 | 1% 미만 | 1 |

### 시각별로 이미 나왔을 확률

그 시각의 스폰 배치까지 한 마리 이상 나왔을 확률입니다. 색이 진할수록 높습니다. (일식 아님, 마감 첫날(D-3) 기준)

| 위성 | 06시 | 08시 | 10시 | 12시 | 14시 | 16시 | 18시 | 20시 | 22시 |
|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| [타이탄](../moons/titan.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.13">2%</span> | <span class="lc-heat" style="--p:0.26">7%</span> | <span class="lc-heat" style="--p:0.38">14%</span> | <span class="lc-heat" style="--p:0.51">26%</span> | <span class="lc-heat" style="--p:0.56">32%</span> | <span class="lc-heat" style="--p:0.57">32%</span> | <span class="lc-heat" style="--p:0.57">32%</span> | <span class="lc-heat" style="--p:0.57">32%</span> |
| [렌드](../moons/rend.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.07">0%</span> | <span class="lc-heat" style="--p:0.16">3%</span> | <span class="lc-heat" style="--p:0.27">8%</span> | <span class="lc-heat" style="--p:0.37">14%</span> | <span class="lc-heat" style="--p:0.45">21%</span> | <span class="lc-heat" style="--p:0.50">25%</span> | <span class="lc-heat" style="--p:0.53">28%</span> | <span class="lc-heat" style="--p:0.54">29%</span> |
| [아터피스](../moons/artifice.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.06">1% 미만</span> | <span class="lc-heat" style="--p:0.12">2%</span> | <span class="lc-heat" style="--p:0.19">4%</span> | <span class="lc-heat" style="--p:0.28">8%</span> | <span class="lc-heat" style="--p:0.36">13%</span> | <span class="lc-heat" style="--p:0.42">18%</span> | <span class="lc-heat" style="--p:0.46">21%</span> |
| [다인](../moons/dine.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.10">1%</span> | <span class="lc-heat" style="--p:0.13">2%</span> | <span class="lc-heat" style="--p:0.18">3%</span> | <span class="lc-heat" style="--p:0.27">7%</span> | <span class="lc-heat" style="--p:0.38">14%</span> | <span class="lc-heat" style="--p:0.42">18%</span> | <span class="lc-heat" style="--p:0.42">18%</span> | <span class="lc-heat" style="--p:0.42">18%</span> |
| [애더먼스](../moons/adamance.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.03">1% 미만</span> | <span class="lc-heat" style="--p:0.06">1% 미만</span> | <span class="lc-heat" style="--p:0.16">2%</span> | <span class="lc-heat" style="--p:0.16">3%</span> |
| [익스페리멘테이션](../moons/experimentation.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.07">0%</span> | <span class="lc-heat" style="--p:0.09">1%</span> | <span class="lc-heat" style="--p:0.10">1%</span> | <span class="lc-heat" style="--p:0.10">1%</span> | <span class="lc-heat" style="--p:0.10">1%</span> | <span class="lc-heat" style="--p:0.10">1%</span> | <span class="lc-heat" style="--p:0.10">1%</span> |
| [어슈어런스](../moons/assurance.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.04">1% 미만</span> | <span class="lc-heat" style="--p:0.06">1% 미만</span> | <span class="lc-heat" style="--p:0.07">0%</span> | <span class="lc-heat" style="--p:0.08">1%</span> | <span class="lc-heat" style="--p:0.09">1%</span> | <span class="lc-heat" style="--p:0.09">1%</span> | <span class="lc-heat" style="--p:0.09">1%</span> |

시각은 스폰 배치의 곡선 시각이라 실제로 나오는 시각과 조금 다릅니다. ([그래프 읽는 법](../moons/forecast.md#그래프-읽는-법))

## 시간대

그 시각에 희귀도가 몇 %로 적용되는지입니다. (100% = 그대로, 0% = 안 나옴) 자세한 설명은 [생명체](index.md#시간대)에 있습니다.

하루 내내 거의 그대로입니다. 가장 낮을 때도 **98%**(06시)입니다.

<svg class="lc-curve" viewBox="0 0 560 210" role="img" aria-label="시간 곡선: 6시 98%, 8시 99%, 10시 100%, 12시 100%, 14시 100%, 16시 100%, 18시 100%, 20시 100%, 22시 100%"><line class="lc-curve__grid" x1="46" x2="544" y1="176.0" y2="176.0"/><text class="lc-curve__tick" x="40" y="180.0" text-anchor="end">0%</text><line class="lc-curve__grid" x1="46" x2="544" y1="95.0" y2="95.0"/><text class="lc-curve__tick" x="40" y="99.0" text-anchor="end">50%</text><line class="lc-curve__base" x1="46" x2="544" y1="14.0" y2="14.0"/><text class="lc-curve__tick" x="40" y="18.0" text-anchor="end">100%</text><text class="lc-curve__tick" x="46.0" y="198" text-anchor="middle">06시</text><text class="lc-curve__tick" x="108.2" y="198" text-anchor="middle">08시</text><text class="lc-curve__tick" x="170.5" y="198" text-anchor="middle">10시</text><text class="lc-curve__tick" x="232.8" y="198" text-anchor="middle">12시</text><text class="lc-curve__tick" x="295.0" y="198" text-anchor="middle">14시</text><text class="lc-curve__tick" x="357.2" y="198" text-anchor="middle">16시</text><text class="lc-curve__tick" x="419.5" y="198" text-anchor="middle">18시</text><text class="lc-curve__tick" x="481.8" y="198" text-anchor="middle">20시</text><text class="lc-curve__tick" x="544.0" y="198" text-anchor="middle">22시</text><polyline class="lc-curve__line" points="46.0,17.2 108.2,15.6 170.5,14.0 232.8,14.0 295.0,14.0 357.2,14.0 419.5,14.0 481.8,14.0 544.0,14.0"/><g class="lc-curve__pt"><title>06시: 98%</title><circle class="lc-curve__hit" cx="46.0" cy="17.2" r="11"/><circle class="lc-curve__dot" cx="46.0" cy="17.2" r="4"/></g><g class="lc-curve__pt"><title>08시: 99%</title><circle class="lc-curve__hit" cx="108.2" cy="15.6" r="11"/><circle class="lc-curve__dot" cx="108.2" cy="15.6" r="4"/></g><g class="lc-curve__pt"><title>10시: 100%</title><circle class="lc-curve__hit" cx="170.5" cy="14.0" r="11"/><circle class="lc-curve__dot" cx="170.5" cy="14.0" r="4"/></g><g class="lc-curve__pt"><title>12시: 100%</title><circle class="lc-curve__hit" cx="232.8" cy="14.0" r="11"/><circle class="lc-curve__dot" cx="232.8" cy="14.0" r="4"/></g><g class="lc-curve__pt"><title>14시: 100%</title><circle class="lc-curve__hit" cx="295.0" cy="14.0" r="11"/><circle class="lc-curve__dot" cx="295.0" cy="14.0" r="4"/></g><g class="lc-curve__pt"><title>16시: 100%</title><circle class="lc-curve__hit" cx="357.2" cy="14.0" r="11"/><circle class="lc-curve__dot" cx="357.2" cy="14.0" r="4"/></g><g class="lc-curve__pt"><title>18시: 100%</title><circle class="lc-curve__hit" cx="419.5" cy="14.0" r="11"/><circle class="lc-curve__dot" cx="419.5" cy="14.0" r="4"/></g><g class="lc-curve__pt"><title>20시: 100%</title><circle class="lc-curve__hit" cx="481.8" cy="14.0" r="11"/><circle class="lc-curve__dot" cx="481.8" cy="14.0" r="4"/></g><g class="lc-curve__pt"><title>22시: 100%</title><circle class="lc-curve__hit" cx="544.0" cy="14.0" r="11"/><circle class="lc-curve__dot" cx="544.0" cy="14.0" r="4"/></g></svg>

??? note "시각별 값"

    | 06시 | 08시 | 10시 | 12시 | 14시 | 16시 | 18시 | 20시 | 22시 |
    |--:|--:|--:|--:|--:|--:|--:|--:|--:|
    | 98% | 99% | 100% | 100% | 100% | 100% | 100% | 100% | 100% |

## 관련 문서

- [생명체 전체 비교](index.md)
- [감지·추격](detection.md)
- [체력·공격·상태](combat.md)
