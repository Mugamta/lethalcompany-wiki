# 비축 벌레 (Hoarding Bug)

**Hoarding Bug** · 실내 몬스터

폐기물 (Scrap)을 둥지로 모읍니다. 둥지 물건을 건드리거나 가까이 있으면 분노합니다.

## 능력치

| 항목 | 값 |
|---|---|
| 체력 (Health) | 3 |
| 공격력 | 30 (화났을 때) |
| 공격 간격 | 0.5초 |
| 이동속도 (m/s) | 6 · 분노 18 |
| 파워 (Power level) · 최대 | 1 · 10 |
| 섬광탄·잽건 | 통함 |
| [레이더 점](../ship/index.md#몬스터-점-크기) (지름 m) | 0.92 |
| 상태 번호 | 0 폐기물 찾기 · 1 운반/둥지 지킴 · 2 분노 |

표 읽는 법은 [생명체](index.md#표-읽는-법)에 있습니다.

컴퓨터 날짜가 **10월 31일**이면 유령 의상을 입고 나옵니다. 능력치는 그대로입니다.

## 감지·추격

- **평소**: 시야 70° / 30m (1.2m 무관)로 지켜보기만 합니다.
- **분노 조건** (하나라도)
    - 둥지에 있던 물건을 들고 있음
    - 둥지 4m 안에 있음 (추격 중이면 8m)
    - 2.5m 안에서 누적 약 2.6초 보임 (0.2초마다 짜증 +0.2, 2.5를 넘으면 분노)
        - **짜증은 줄지 않고 하루 내내 쌓입니다.**
- **분노 시간**: 3.25초 (계속 갱신됨)
    - 단, **"도둑맞음" 물건이 하나라도 있으면 분노가 끝나지 않습니다.** 벌레가 그 물건이 바닥에 놓인 것을 볼 때(60° / 30m)까지 이어집니다.
    - 둥지 물건 목록은 모든 벌레가 같이 쓰므로, 하나를 훔치면 **맵의 모든 비축 벌레가** 보이는 사람을 공격합니다.
- 섬광탄·잽건으로 기절시키면 4초 동안 기절시킨 사람에게 화를 냅니다.
- 둥지 물건이 1개뿐이고 그 물건이 둥지에서 4m 넘게 떨어져 있으면, 둥지 근처에 있다고 화내지 않습니다.
- **놓치면**: 2.5초 동안 안 보이면 마지막 위치 주변을 뒤지고, 15초면 둥지로 돌아갑니다.

## 둥지

- 다른 비축 벌레의 둥지가 벽 없이 보이면 **그 둥지를 같이 씁니다.** 아니면 가장 가까운 AI 지점에 새로 만듭니다.
    - 벤트 (Vent)에서 나온 직후에 정합니다. 그래서 둥지는 대개 **나온 벤트 바로 근처**입니다.
- 둥지에 도착하면 물건을 내려놓고 15초까지 기다립니다. 6m 안에 주울 물건이 보이면 바로 다시 나갑니다.

### 주워 가는 물건

- 시야 60° / 40m(5m 무관)에 보이는 물건을 주워 둥지로 가져갑니다.
- **거의 모든 아이템**이 대상입니다. 폐기물뿐 아니라 상점 장비, 열쇠 (Key), 장치 (Apparatus), 다른 알·벌집 (Hive), 바닥에 놓인 **플레이어 시체 (Body)**도 가져갑니다.
    - 안 줍는 것: [맨이터](maneater.md) 아기, 누가 들고 있는 시체, 손에서 부서져 사라진 물건
- 플레이어가 손에 든 물건도 4% 확률로 노립니다(주머니에 넣은 건 빼고).
- 화나면 들고 있던 물건을 그 자리에 떨어뜨립니다.
- 둥지 물건을 플레이어가 들고 가면 "도둑맞음"으로 표시하고, 그 물건을 든 사람에게 분노합니다.

### 동기화

- 둥지 위치(`HoarderBugAI.nestPosition`)는 모든 클라이언트에 동기화됩니다.
- 아직 안 정해졌으면 (0, 0, 0)입니다.
- 상태를 직접 확인할 때 보는 값: `heldItem`, `watchingPlayer`, `angryAtPlayer`

## 침공 레벨

비축 벌레 파워가 30인 레벨에서는 실내 스폰 마릿수가 +2 됩니다. ([스폰](../moons/spawning.md))
침공은 위성마다 [정해진 던전에서만](../moons/index.md#침공이-일어나는-날) 일어납니다.

## 여러 명일 때

- **짜증 수치는 벌레 한 마리에 하나**입니다.
    - 2.5m 안에 보이는 사람마다 따로 더해지므로, 두 명이 붙어 있으면 두 배 빨리 찹니다.
    - 분노 대상은 마지막으로 2.5를 넘긴 사람입니다.
- 둥지 물건 목록은 **모든 비축 벌레가 같이** 씁니다. 어느 벌레 둥지의 물건이든 들고 있으면, 그걸 본 벌레가 그 사람에게 화를 냅니다.
- 화는 한 번에 **한 명**(`angryAtPlayer`)에게만 냅니다. 둥지 4m 안에 여러 명이 있으면 검사 순서상 먼저 걸린 사람입니다.
- 평소 쳐다보는 사람은 가장 가까운 사람입니다. 둥지를 지키는 중이면 둥지에 가장 가까운 사람입니다.
- 화가 난 사람이 보이는 동안에는 그 사람만 쳐다봅니다.

## 등장 확률

- **하루 동안**: 그날 한 마리 이상 나올 확률입니다. 마감 첫날(D-3) ~ 마감날(D-0) 범위이며, 마감이 가까울수록 높습니다.
- **한 번 뽑을 때**: 실내 몬스터를 한 마리 뽑을 때 이 몬스터가 나올 확률입니다. (희귀도 × [시간 곡선](#시간대)) 시각에 따라 달라지면 범위로 적었습니다.
- 몬스터를 죽이지 않았다고 보고 계산했습니다. 계산 방법은 [시간대별 기대 스폰](../moons/forecast.md#계산-방법)에 있습니다.
- 표에 없는 위성에는 나오지 않습니다.

| 위성 | 하루 동안 | 하루 동안 (일식) | 한 번 뽑을 때 | 희귀도 |
|---|--:|--:|--:|--:|
| [엠브리온](../moons/embrion.md) | 90 ~ 91% | 88 ~ 89% | 27 ~ 31% | 86 |
| [애더먼스](../moons/adamance.md) | 74% | 76 ~ 77% | 13% | 41 |
| [어슈어런스](../moons/assurance.md) | 73 ~ 74% | 73 ~ 74% | 23% | 78 |
| [마치](../moons/march.md) | 70% | 72 ~ 73% | 10 ~ 11% | 36 |
| [보우](../moons/vow.md) | 67 ~ 69% | 69 ~ 70% | 18 ~ 19% | 63 |
| [타이탄](../moons/titan.md) | 62 ~ 63% | 64% | 6 ~ 7% | 38 |
| [아터피스](../moons/artifice.md) | 51 ~ 53% | 56% | 8% | 95 |
| [오펜스](../moons/offense.md) | 48 ~ 49% | 50% | 7% | 16 |
| [다인](../moons/dine.md) | 44 ~ 46% | 46% | 7 ~ 9% | 7 |
| [익스페리멘테이션](../moons/experimentation.md) | 39% | 40% | 12 ~ 13% | 28 |

### 시각별로 이미 나왔을 확률

그 시각의 스폰 배치까지 한 마리 이상 나왔을 확률입니다. 색이 진할수록 높습니다. (일식 아님, 마감 첫날(D-3) 기준)

| 위성 | 06시 | 08시 | 10시 | 12시 | 14시 | 16시 | 18시 | 20시 | 22시 |
|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| [엠브리온](../moons/embrion.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.18">3%</span> | <span class="lc-heat" style="--p:0.63">40%</span> | <span class="lc-heat" style="--p:0.79">63%</span> | <span class="lc-heat" style="--p:0.84">71%</span> | <span class="lc-heat" style="--p:0.89">80%</span> | <span class="lc-heat" style="--p:0.94">89%</span> | <span class="lc-heat" style="--p:0.95">90%</span> | <span class="lc-heat" style="--p:0.95">91%</span> |
| [애더먼스](../moons/adamance.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.12">2%</span> | <span class="lc-heat" style="--p:0.23">5%</span> | <span class="lc-heat" style="--p:0.46">22%</span> | <span class="lc-heat" style="--p:0.85">72%</span> | <span class="lc-heat" style="--p:0.86">74%</span> |
| [어슈어런스](../moons/assurance.md) | <span class="lc-heat" style="--p:0.29">8%</span> | <span class="lc-heat" style="--p:0.43">19%</span> | <span class="lc-heat" style="--p:0.56">31%</span> | <span class="lc-heat" style="--p:0.67">45%</span> | <span class="lc-heat" style="--p:0.76">57%</span> | <span class="lc-heat" style="--p:0.81">66%</span> | <span class="lc-heat" style="--p:0.85">72%</span> | <span class="lc-heat" style="--p:0.85">73%</span> | <span class="lc-heat" style="--p:0.86">73%</span> |
| [마치](../moons/march.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.06">1% 미만</span> | <span class="lc-heat" style="--p:0.19">4%</span> | <span class="lc-heat" style="--p:0.34">12%</span> | <span class="lc-heat" style="--p:0.52">27%</span> | <span class="lc-heat" style="--p:0.70">49%</span> | <span class="lc-heat" style="--p:0.81">66%</span> | <span class="lc-heat" style="--p:0.84">70%</span> | <span class="lc-heat" style="--p:0.84">70%</span> |
| [보우](../moons/vow.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.17">3%</span> | <span class="lc-heat" style="--p:0.37">13%</span> | <span class="lc-heat" style="--p:0.57">32%</span> | <span class="lc-heat" style="--p:0.79">62%</span> | <span class="lc-heat" style="--p:0.82">67%</span> | <span class="lc-heat" style="--p:0.82">67%</span> | <span class="lc-heat" style="--p:0.82">67%</span> |
| [타이탄](../moons/titan.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.20">4%</span> | <span class="lc-heat" style="--p:0.38">15%</span> | <span class="lc-heat" style="--p:0.56">31%</span> | <span class="lc-heat" style="--p:0.71">50%</span> | <span class="lc-heat" style="--p:0.79">62%</span> | <span class="lc-heat" style="--p:0.79">63%</span> | <span class="lc-heat" style="--p:0.79">63%</span> | <span class="lc-heat" style="--p:0.79">63%</span> |
| [아터피스](../moons/artifice.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.09">1%</span> | <span class="lc-heat" style="--p:0.19">4%</span> | <span class="lc-heat" style="--p:0.31">10%</span> | <span class="lc-heat" style="--p:0.45">20%</span> | <span class="lc-heat" style="--p:0.57">32%</span> | <span class="lc-heat" style="--p:0.65">42%</span> | <span class="lc-heat" style="--p:0.71">51%</span> |
| [오펜스](../moons/offense.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.13">2%</span> | <span class="lc-heat" style="--p:0.31">10%</span> | <span class="lc-heat" style="--p:0.52">27%</span> | <span class="lc-heat" style="--p:0.65">42%</span> | <span class="lc-heat" style="--p:0.68">47%</span> | <span class="lc-heat" style="--p:0.69">47%</span> | <span class="lc-heat" style="--p:0.69">48%</span> |
| [다인](../moons/dine.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.20">4%</span> | <span class="lc-heat" style="--p:0.25">6%</span> | <span class="lc-heat" style="--p:0.31">9%</span> | <span class="lc-heat" style="--p:0.43">19%</span> | <span class="lc-heat" style="--p:0.60">36%</span> | <span class="lc-heat" style="--p:0.67">45%</span> | <span class="lc-heat" style="--p:0.68">46%</span> | <span class="lc-heat" style="--p:0.68">46%</span> |
| [익스페리멘테이션](../moons/experimentation.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.14">2%</span> | <span class="lc-heat" style="--p:0.30">9%</span> | <span class="lc-heat" style="--p:0.47">22%</span> | <span class="lc-heat" style="--p:0.60">36%</span> | <span class="lc-heat" style="--p:0.63">39%</span> | <span class="lc-heat" style="--p:0.63">39%</span> | <span class="lc-heat" style="--p:0.63">39%</span> | <span class="lc-heat" style="--p:0.63">39%</span> |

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
