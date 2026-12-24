# 만티코일 (Manticoil)

**Manticoil** · 주간 몬스터

들판을 날아다니는 새. 공격하지 않습니다.

## 능력치

| 항목 | 값 |
|---|---|
| 체력 (Health) | 2 |
| 공격력 | 없음 |
| 공격 간격 | — |
| 이동속도 (m/s) | 5~19 |
| 파워 (Power level) · 최대 | 1 · 16 |
| 섬광탄·잽건 | 통함 |
| [레이더 점](../ship/index.md#몬스터-점-크기) (지름 m) | 약 0.37 (몸통 뼈에 붙어 같이 움직임) |

표 읽는 법은 [생명체](index.md#표-읽는-법)에 있습니다.

## 감지·추격

- 공격하지 않습니다.
- **날아오름**: 시야 80° / 8m 안에 사람이 보이거나, 소리가 들리면(크기 ÷ 거리 > 0.01, 벽 너머는 절반) 날아오릅니다.
- 한 마리가 날면 **8m 안의 다른 만티코일도** 같이 납니다.
- 날면서 점점 빨라져 최대 19m/s.
- 날다가 사람이 보이면(80° / 10m) 그 사람에게서 먼 곳으로 10~20초 동안 날아갑니다.
- 8~20초 날다가 내려앉습니다.
    - 내려앉을 곳 16m 안에 사람이 있으면 앉지 않고 더 납니다.
    - 100m 안에 앉아 있는 만티코일이 있으면 그 근처로 날아가 앉습니다. 그래서 무리 지어 앉습니다.
- **한 대만 맞아도 죽습니다.**
- 기절하면 땅에 떨어졌다가, 풀리면 날아오릅니다. 기절할 때도 8m 안의 다른 만티코일이 날아오릅니다.
- 낮 몬스터라 떠날 시각이 되면 날아가 7초 뒤 사라집니다.

## 내는 소리

눈 없는 개가 들으면 이 몬스터 쪽으로 갑니다.

| 소리 | 범위 | 크기 | 개가 바로 분노 |
|---|--:|--:|--:|
| 울음 | 12m | 0.6 | 10.8m |

- 날아오를 때 한 번 울고, 나는 동안에도 날갯짓마다 5% 확률로 웁니다(0.7초에 한 번까지).

## 등장 확률

- **하루 동안**: 그날 한 마리 이상 나올 확률입니다. 주간 몬스터는 날씨·마감과 관계없습니다.
- **한 번 뽑을 때**: 주간 몬스터를 한 마리 뽑을 때 이 몬스터가 나올 확률입니다. (희귀도 × [시간 곡선](#시간대)) 시각에 따라 달라지면 범위로 적었습니다.
- 몬스터를 죽이지 않았다고 보고 계산했습니다. 계산 방법은 [시간대별 기대 스폰](../moons/forecast.md#계산-방법)에 있습니다.
- 표에 없는 위성에는 나오지 않습니다.

| 위성 | 하루 동안 | 한 번 뽑을 때 | 희귀도 |
|---|--:|--:|--:|
| [어슈어런스](../moons/assurance.md) | 99% | 56 ~ 79% | 100 |
| [애더먼스](../moons/adamance.md) | 97% | 63 ~ 71% | 63 |
| [마치](../moons/march.md) | 97% | 47 ~ 82% | 83 |
| [보우](../moons/vow.md) | 95% | 58 ~ 81% | 100 |
| [아터피스](../moons/artifice.md) | 82% | 54 ~ 67% | 90 |
| [익스페리멘테이션](../moons/experimentation.md) | 81% | 57 ~ 74% | 74 |
| [오펜스](../moons/offense.md) | 15% | 100% | 100 |

### 시각별로 이미 나왔을 확률

그 시각의 스폰 배치까지 한 마리 이상 나왔을 확률입니다. 색이 진할수록 높습니다. (주간 몬스터는 날씨·마감과 관계없습니다)

| 위성 | 08시 | 10시 | 12시 | 14시 | 16시 | 18시 | 20시 | 22시 |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| [어슈어런스](../moons/assurance.md) | <span class="lc-heat" style="--p:0.99">99%</span> | <span class="lc-heat" style="--p:0.99">99%</span> | <span class="lc-heat" style="--p:0.99">99%</span> | <span class="lc-heat" style="--p:0.99">99%</span> | <span class="lc-heat" style="--p:0.99">99%</span> | <span class="lc-heat" style="--p:0.99">99%</span> | <span class="lc-heat" style="--p:0.99">99%</span> | <span class="lc-heat" style="--p:0.99">99%</span> |
| [애더먼스](../moons/adamance.md) | <span class="lc-heat" style="--p:0.87">76%</span> | <span class="lc-heat" style="--p:0.96">93%</span> | <span class="lc-heat" style="--p:0.99">97%</span> | <span class="lc-heat" style="--p:0.99">97%</span> | <span class="lc-heat" style="--p:0.99">97%</span> | <span class="lc-heat" style="--p:0.99">97%</span> | <span class="lc-heat" style="--p:0.99">97%</span> | <span class="lc-heat" style="--p:0.99">97%</span> |
| [마치](../moons/march.md) | <span class="lc-heat" style="--p:0.83">68%</span> | <span class="lc-heat" style="--p:0.96">92%</span> | <span class="lc-heat" style="--p:0.98">97%</span> | <span class="lc-heat" style="--p:0.98">97%</span> | <span class="lc-heat" style="--p:0.98">97%</span> | <span class="lc-heat" style="--p:0.98">97%</span> | <span class="lc-heat" style="--p:0.98">97%</span> | <span class="lc-heat" style="--p:0.98">97%</span> |
| [보우](../moons/vow.md) | <span class="lc-heat" style="--p:0.80">64%</span> | <span class="lc-heat" style="--p:0.94">88%</span> | <span class="lc-heat" style="--p:0.98">95%</span> | <span class="lc-heat" style="--p:0.98">95%</span> | <span class="lc-heat" style="--p:0.98">95%</span> | <span class="lc-heat" style="--p:0.98">95%</span> | <span class="lc-heat" style="--p:0.98">95%</span> | <span class="lc-heat" style="--p:0.98">95%</span> |
| [아터피스](../moons/artifice.md) | <span class="lc-heat" style="--p:0.68">47%</span> | <span class="lc-heat" style="--p:0.85">73%</span> | <span class="lc-heat" style="--p:0.91">82%</span> | <span class="lc-heat" style="--p:0.91">82%</span> | <span class="lc-heat" style="--p:0.91">82%</span> | <span class="lc-heat" style="--p:0.91">82%</span> | <span class="lc-heat" style="--p:0.91">82%</span> | <span class="lc-heat" style="--p:0.91">82%</span> |
| [익스페리멘테이션](../moons/experimentation.md) | <span class="lc-heat" style="--p:0.70">48%</span> | <span class="lc-heat" style="--p:0.83">68%</span> | <span class="lc-heat" style="--p:0.90">81%</span> | <span class="lc-heat" style="--p:0.90">81%</span> | <span class="lc-heat" style="--p:0.90">81%</span> | <span class="lc-heat" style="--p:0.90">81%</span> | <span class="lc-heat" style="--p:0.90">81%</span> | <span class="lc-heat" style="--p:0.90">81%</span> |
| [오펜스](../moons/offense.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.22">5%</span> | <span class="lc-heat" style="--p:0.39">15%</span> | <span class="lc-heat" style="--p:0.39">15%</span> | <span class="lc-heat" style="--p:0.39">15%</span> | <span class="lc-heat" style="--p:0.39">15%</span> | <span class="lc-heat" style="--p:0.39">15%</span> | <span class="lc-heat" style="--p:0.39">15%</span> |

시각은 스폰 배치의 곡선 시각이라 실제로 나오는 시각과 조금 다릅니다. ([그래프 읽는 법](../moons/forecast.md#그래프-읽는-법))

## 시간대

그 시각에 희귀도가 몇 %로 적용되는지입니다. (100% = 그대로, 0% = 안 나옴) 자세한 설명은 [생명체](index.md#시간대)에 있습니다.

늦을수록 낮아져 22시에는 **44%**입니다.

<svg class="lc-curve" viewBox="0 0 560 210" role="img" aria-label="시간 곡선: 6시 100%, 8시 100%, 10시 100%, 12시 100%, 14시 100%, 16시 93%, 18시 84%, 20시 69%, 22시 44%"><line class="lc-curve__grid" x1="46" x2="544" y1="176.0" y2="176.0"/><text class="lc-curve__tick" x="40" y="180.0" text-anchor="end">0%</text><line class="lc-curve__grid" x1="46" x2="544" y1="95.0" y2="95.0"/><text class="lc-curve__tick" x="40" y="99.0" text-anchor="end">50%</text><line class="lc-curve__base" x1="46" x2="544" y1="14.0" y2="14.0"/><text class="lc-curve__tick" x="40" y="18.0" text-anchor="end">100%</text><text class="lc-curve__tick" x="46.0" y="198" text-anchor="middle">06시</text><text class="lc-curve__tick" x="108.2" y="198" text-anchor="middle">08시</text><text class="lc-curve__tick" x="170.5" y="198" text-anchor="middle">10시</text><text class="lc-curve__tick" x="232.8" y="198" text-anchor="middle">12시</text><text class="lc-curve__tick" x="295.0" y="198" text-anchor="middle">14시</text><text class="lc-curve__tick" x="357.2" y="198" text-anchor="middle">16시</text><text class="lc-curve__tick" x="419.5" y="198" text-anchor="middle">18시</text><text class="lc-curve__tick" x="481.8" y="198" text-anchor="middle">20시</text><text class="lc-curve__tick" x="544.0" y="198" text-anchor="middle">22시</text><line class="lc-curve__leave" x1="231.7" x2="231.7" y1="14" y2="176"/><text class="lc-curve__note" x="236.7" y="26" text-anchor="start">11:58 떠남</text><polyline class="lc-curve__line" points="46.0,14.0 108.2,14.0 170.5,14.0 232.8,14.0 295.0,14.0 357.2,25.3 419.5,39.9 481.8,64.2 544.0,104.7"/><g class="lc-curve__pt"><title>06시: 100%</title><circle class="lc-curve__hit" cx="46.0" cy="14.0" r="11"/><circle class="lc-curve__dot" cx="46.0" cy="14.0" r="4"/></g><g class="lc-curve__pt"><title>08시: 100%</title><circle class="lc-curve__hit" cx="108.2" cy="14.0" r="11"/><circle class="lc-curve__dot" cx="108.2" cy="14.0" r="4"/></g><g class="lc-curve__pt"><title>10시: 100%</title><circle class="lc-curve__hit" cx="170.5" cy="14.0" r="11"/><circle class="lc-curve__dot" cx="170.5" cy="14.0" r="4"/></g><g class="lc-curve__pt"><title>12시: 100%</title><circle class="lc-curve__hit" cx="232.8" cy="14.0" r="11"/><circle class="lc-curve__dot" cx="232.8" cy="14.0" r="4"/></g><g class="lc-curve__pt"><title>14시: 100%</title><circle class="lc-curve__hit" cx="295.0" cy="14.0" r="11"/><circle class="lc-curve__dot" cx="295.0" cy="14.0" r="4"/></g><g class="lc-curve__pt"><title>16시: 93%</title><circle class="lc-curve__hit" cx="357.2" cy="25.3" r="11"/><circle class="lc-curve__dot" cx="357.2" cy="25.3" r="4"/></g><g class="lc-curve__pt"><title>18시: 84%</title><circle class="lc-curve__hit" cx="419.5" cy="39.9" r="11"/><circle class="lc-curve__dot" cx="419.5" cy="39.9" r="4"/></g><g class="lc-curve__pt"><title>20시: 69%</title><circle class="lc-curve__hit" cx="481.8" cy="64.2" r="11"/><circle class="lc-curve__dot" cx="481.8" cy="64.2" r="4"/></g><g class="lc-curve__pt"><title>22시: 44%</title><circle class="lc-curve__hit" cx="544.0" cy="104.7" r="11"/><circle class="lc-curve__dot" cx="544.0" cy="104.7" r="4"/></g></svg>

??? note "시각별 값"

    | 06시 | 08시 | 10시 | 12시 | 14시 | 16시 | 18시 | 20시 | 22시 | 떠남 |
    |--:|--:|--:|--:|--:|--:|--:|--:|--:|---|
    | 100% | 100% | 100% | 100% | 100% | 93% | 84% | 69% | 44% | 11:58 |

주간 몬스터는 "떠남" 시각이 지나면 떠나고, 그 뒤로는 스폰되지도 않습니다.

## 관련 문서

- [생명체 전체 비교](index.md)
- [감지·추격](detection.md)
- [체력·공격·상태](combat.md)
