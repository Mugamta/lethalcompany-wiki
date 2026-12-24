# 광대 (Jester)

**Jester** · 실내 몬스터

따라다니다 태엽을 감고, 튀어나오면 시설 안 아무나 쫓습니다.

## 능력치

| 항목 | 값 |
|---|---|
| 체력 (Health) | 불가 |
| 공격력 | 즉사 |
| 공격 간격 | — |
| 이동속도 (m/s) | 5 · 튀어나온 뒤 0→18 |
| 파워 (Power level) · 최대 | 3 · 1 |
| 섬광탄·잽건 | 통함 |
| [레이더 점](../ship/index.md#몬스터-점-크기) (지름 m) | 1.19 |
| 상태 번호 | 2 공격/추격 |

표 읽는 법은 [생명체](index.md#표-읽는-법)에 있습니다.

## 감지·추격

1. 시야 70° / 40m에 보이고 걸어갈 길이 있으면 따라다닙니다. 대상 **4m 앞**에서 멈춥니다.
2. 13~21초 뒤 태엽을 감기 시작합니다. 혼자면 25~42초 뒤.
3. 35~40초 뒤 튀어나옵니다.
4. 튀어나온 뒤에는 거리 제한 없이 시설 안 아무나 쫓습니다.

## 튀어나온 뒤

- 속도가 초당 1.45씩 올라 최대 **18m/s**까지 빨라집니다.
- 닿으면 즉사합니다. 시체 (Body)를 2초쯤 물고 있다가 놓습니다.
- **시설 안에 살아 있는 플레이어가 아무도 없으면 바로** 상자로 돌아갑니다(상태 0). 모두 밖으로 나가면 됩니다.
    - 코드에는 5초를 세는 타이머가 있지만 쓰이지 않습니다. 타이머를 채우는 조건(`targetingPlayer`)이 한 번도 켜지지 않아, 아무도 없다고 확인된 그 프레임에 돌아갑니다.
- 기절하면 그 자리에 멈춥니다.
- 상자 상태에서는 몸이 단단해 막히고, 튀어나온 뒤에는 몸을 통과합니다.

## 상자 상태에서 보이는 동작

태엽을 감을 때(상태 1)는 **반드시 음악이 나옵니다.** 음악 없이 상자가 움직인다면 아래 중 하나입니다.

| 보이는 모습 | 정체 | 소리 |
|---|---|---|
| 상자가 위로 **훌쩍 뛰어오르며** 앞으로 나옴 (약 0.9초) | **스폰 동작**(`JesterLeaveVent`). 환풍구에서 나올 때 한 번 | 없음 |
| 상자가 통통 튀듯 위아래로 흔들리고 태엽 손잡이가 조금 흔들림 | **걷기**(`WalkDocile`). 따라다니는 중(상태 0) | 없음 |
| 태엽이 크게 돎 | **태엽 감기**(`JesterTurnCrank`, 상태 1) | 음악 + 태엽 소리 |
| 상자가 튀어 오르다 (약 1.4초) 다시 닫힌 상자로 돌아감 | **모두 밖에 있을 때 튀어나옴**(`JesterPopUp`), 호스트 화면. 바로 상태 0으로 돌아감 | 없음 |
| 돌아다니면서 **태엽 감는 동작을 계속** 함 | **모두 밖에 있을 때 튀어나옴**, 다른 플레이어 화면. 태엽 감기 동작에 갇힌 채 상태 0 | 음악 없음 |

- 스폰 동작은 상자가 약 0.7m 솟았다가 앞으로 나오는 동작이라 "튀어나오지 않은 채 점프"처럼 보입니다. 태엽은 돌지 않습니다.
- 걷기 동작은 2배속으로 재생되고 상자가 약 15cm씩 오르내립니다. 태엽 손잡이도 같이 흔들리지만 감는 게 아닙니다.
- 태엽을 감는 중에 기절하면 태엽과 음악이 **같이** 멈춥니다. 태엽이 돌면서 음악이 안 나는 경우는 [모두 밖에 있을 때 튀어나오면](#모두-밖에-있을-때-튀어나오면)의 다른 플레이어 화면뿐입니다.
- 값은 에셋의 애니메이션 클립에서 읽었습니다.

### 모두 밖에 있을 때 튀어나오면

태엽을 감는 중(상태 1)에는 사람이 시설 안에 있는지 확인하지 않습니다. 모두 밖으로 나가도 음악과 함께 끝까지 감고 튀어나온 뒤, **바로** 상자 상태(상태 0)로 돌아갑니다.

| 화면 | 보이는 것 |
|---|---|
| 호스트 (광대를 맡은 컴퓨터) | 소리 없이 **한 번** 튀었다가(약 1.4초) 닫힌 상자로 돌아감 |
| 다른 플레이어 | 음악 없이 **태엽 감는 동작을 계속 반복**하며 돌아다님. 태엽 소리는 남. 다음에 진짜로 튀어나올 때까지 이어짐 |

- 다른 플레이어 화면의 모습은 게임 안에서 확인했습니다. 튀어나오기 직전에 전원이 밖으로 나간 판에서, 게스트 화면의 광대가 음악 없이 계속 통통 튀면서 태엽 감는 동작을 했습니다.
- 다시 감기 시작할 때(상태 1)는 음악이 정상으로 나옵니다. 모습은 이미 태엽 감기라 달라지지 않습니다.
- 그 뒤에는 처음 스폰된 것처럼 감기 시간·튀어나오는 시간을 새로 정하고, 따라다니기부터 다시 시작합니다.

??? note "왜 이렇게 되나 (코드)"
    튀어나오는 판정은 광대를 맡은 컴퓨터(보통 호스트)가 합니다.

    - 이 컴퓨터는 튀어나오는 그 프레임에 시설 안에 아무도 없다고 확인하고, **같은 프레임에** 바로 상자 상태로 돌아갑니다.
    - 그래서 "튀어나옴(2)"과 "상자(0)" 두 상태 변경이 한꺼번에 다른 플레이어에게 전달됩니다.
    - 다음 프레임에는 상자 상태로 초기화하면서 **모든 소리를 끕니다.**

    **호스트 화면**

    1. 튀어나오는 프레임에 음악을 끄고, 튀어나오는 소리와 비명을 틀고, 튀어나오는 동작(`JesterPopUp`)을 시작합니다.
    2. 다음 프레임에 소리를 모두 끕니다. 튀어나오는 소리와 비명은 한 프레임 만에 꺼져서 들리지 않습니다.
    3. 튀어나오는 동작은 중간에 끊을 수 없게 되어 있어 **끝까지(약 1.4초) 재생됩니다.** 그 뒤 0.1초 동안 닫힌 상자 모습으로 돌아갑니다.

    **다른 플레이어 화면**

    1. 두 상태 변경이 같은 프레임에 도착하면, "튀어나옴"을 한 프레임도 거치지 않고 바로 상자 상태로 갑니다. 튀어나오는 동작을 켜는 신호(`poppedOut`)가 한 번도 켜지지 않습니다.
    2. 상자 상태로 초기화하면서 음악을 끄고 태엽 감기 신호(`turningCrank`)도 끕니다.
    3. 그런데 애니메이터의 **태엽 감기 동작에서 빠져나가는 길은 "튀어나옴" 하나뿐**입니다. 태엽 감기 신호를 꺼도 돌아가는 길이 없습니다.
    4. 그래서 광대는 따라다니기(상태 0)를 하면서도 모습은 태엽 감는 동작을 반복합니다.
    5. 다음에 진짜로 튀어나올 때 튀어나오는 동작으로 넘어가면서 정상으로 돌아옵니다.

    - 두 상태 변경이 서로 다른 프레임에 도착하면 호스트 화면처럼 한 번만 튀고 끝납니다. 보통은 같은 프레임에 보낸 신호라 함께 도착합니다.
    - 음악은 안 나지만 **태엽 소리는 계속 납니다.**
        - 태엽 감기 동작(`JesterTurnCrank`, 3.33초 반복)에는 태엽 소리 이벤트가 4번 붙어 있습니다(0.25·1.05·1.95·2.73초, 에셋 값).
        - 이벤트(`PlayAudioAnimationEvent.PlayAudio1RandomClip`)는 `TurnCrank1~3` 중 하나를 `SFXAudio`로 틉니다.
        - 상자 상태로 돌아갈 때 `SFXAudio`를 한 번 끌 뿐이라, 그 뒤 반복되는 이벤트는 막지 못합니다.
        - 이 소리는 몬스터가 듣지 못합니다(`playAudibleNoise` 꺼짐).

## 여러 명일 때

- **따라다니기(상태 0)**: 시야 안에서 가장 가까운 사람을 따라갑니다. 다른 사람이 3m 넘게 더 가까워야 바꿉니다.
- **한 번이라도 누군가를 보면** 감기까지 남은 시간이 계속 줄어듭니다. 그 사람이 시야에서 사라져도 멈추지 않습니다.
- 감기 시간 13~21초는 2명 이상일 때입니다. 혼자 하면 25~42초로 늘어납니다.
- **튀어나온 뒤(상태 2)**: 시야와 상관없이 시설 안에서 **가장 가까운 사람**을 쫓습니다. 다른 사람이 4m 넘게 더 가까워야 바꿉니다.
- 한 명을 죽이면 시체를 무는 동안(약 2~4초) 멈췄다가, 그다음 가까운 사람을 쫓습니다. 한 번에 한 명씩 죽입니다.
- 시설 안에 살아 있는 사람이 하나라도 남아 있으면 상자로 돌아가지 않습니다. **모두** 나가야 합니다.

## 기절에 주의

- 태엽을 감기 **전**(따라다니는 중)에 기절시키면, 감기까지 남은 시간이 **15배 빨리** 줄어듭니다. 섬광탄을 쓰면 오히려 더 빨리 감기 시작합니다.

## 등장 확률

- **하루 동안**: 그날 한 마리 이상 나올 확률입니다. 마감 첫날(D-3) ~ 마감날(D-0) 범위이며, 마감이 가까울수록 높습니다.
- **한 번 뽑을 때**: 실내 몬스터를 한 마리 뽑을 때 이 몬스터가 나올 확률입니다. (희귀도 × [시간 곡선](#시간대)) 시각에 따라 달라지면 범위로 적었습니다.
- 몬스터를 죽이지 않았다고 보고 계산했습니다. 계산 방법은 [시간대별 기대 스폰](../moons/forecast.md#계산-방법)에 있습니다.
- 표에 없는 위성에는 나오지 않습니다.

| 위성 | 하루 동안 | 하루 동안 (일식) | 한 번 뽑을 때 | 희귀도 |
|---|--:|--:|--:|--:|
| [타이탄](../moons/titan.md) | 77 ~ 78% | 76 ~ 77% | 10 ~ 12% | 71 |
| [렌드](../moons/rend.md) | 60 ~ 61% | 60% | 12 ~ 14% | 60 |
| [아터피스](../moons/artifice.md) | 42 ~ 44% | 41 ~ 42% | 6 ~ 8% | 92 |
| [다인](../moons/dine.md) | 27% | 24 ~ 25% | 4 ~ 6% | 6 |
| [마치](../moons/march.md) | 1% 미만 | 1% 미만 | 1% 미만 | 1 |
| [애더먼스](../moons/adamance.md) | 1% 미만 | 1% 미만 | 1% 미만 | 1 |

### 시각별로 이미 나왔을 확률

그 시각의 스폰 배치까지 한 마리 이상 나왔을 확률입니다. 색이 진할수록 높습니다. (일식 아님, 마감 첫날(D-3) 기준)

| 위성 | 06시 | 08시 | 10시 | 12시 | 14시 | 16시 | 18시 | 20시 | 22시 |
|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| [타이탄](../moons/titan.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.26">7%</span> | <span class="lc-heat" style="--p:0.48">23%</span> | <span class="lc-heat" style="--p:0.69">47%</span> | <span class="lc-heat" style="--p:0.83">69%</span> | <span class="lc-heat" style="--p:0.88">78%</span> | <span class="lc-heat" style="--p:0.88">78%</span> | <span class="lc-heat" style="--p:0.88">78%</span> | <span class="lc-heat" style="--p:0.88">78%</span> |
| [렌드](../moons/rend.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.10">1%</span> | <span class="lc-heat" style="--p:0.27">7%</span> | <span class="lc-heat" style="--p:0.43">18%</span> | <span class="lc-heat" style="--p:0.57">33%</span> | <span class="lc-heat" style="--p:0.68">46%</span> | <span class="lc-heat" style="--p:0.75">56%</span> | <span class="lc-heat" style="--p:0.77">60%</span> | <span class="lc-heat" style="--p:0.78">61%</span> |
| [아터피스](../moons/artifice.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.09">1%</span> | <span class="lc-heat" style="--p:0.18">3%</span> | <span class="lc-heat" style="--p:0.29">8%</span> | <span class="lc-heat" style="--p:0.42">18%</span> | <span class="lc-heat" style="--p:0.54">29%</span> | <span class="lc-heat" style="--p:0.61">37%</span> | <span class="lc-heat" style="--p:0.65">42%</span> |
| [다인](../moons/dine.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.16">3%</span> | <span class="lc-heat" style="--p:0.19">4%</span> | <span class="lc-heat" style="--p:0.25">6%</span> | <span class="lc-heat" style="--p:0.36">13%</span> | <span class="lc-heat" style="--p:0.48">23%</span> | <span class="lc-heat" style="--p:0.51">26%</span> | <span class="lc-heat" style="--p:0.52">27%</span> | <span class="lc-heat" style="--p:0.52">27%</span> |
| [마치](../moons/march.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> |
| [애더먼스](../moons/adamance.md) | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> | <span class="lc-heat" style="--p:0.00">0%</span> |

시각은 스폰 배치의 곡선 시각이라 실제로 나오는 시각과 조금 다릅니다. ([그래프 읽는 법](../moons/forecast.md#그래프-읽는-법))

## 시간대

그 시각에 희귀도가 몇 %로 적용되는지입니다. (100% = 그대로, 0% = 안 나옴) 자세한 설명은 [생명체](index.md#시간대)에 있습니다.

이른 시간에는 **81%**로 낮고, 늦을수록 올라갑니다.

<svg class="lc-curve" viewBox="0 0 560 210" role="img" aria-label="시간 곡선: 6시 81%, 8시 86%, 10시 90%, 12시 93%, 14시 95%, 16시 96%, 18시 96%, 20시 97%, 22시 98%"><line class="lc-curve__grid" x1="46" x2="544" y1="176.0" y2="176.0"/><text class="lc-curve__tick" x="40" y="180.0" text-anchor="end">0%</text><line class="lc-curve__grid" x1="46" x2="544" y1="95.0" y2="95.0"/><text class="lc-curve__tick" x="40" y="99.0" text-anchor="end">50%</text><line class="lc-curve__base" x1="46" x2="544" y1="14.0" y2="14.0"/><text class="lc-curve__tick" x="40" y="18.0" text-anchor="end">100%</text><text class="lc-curve__tick" x="46.0" y="198" text-anchor="middle">06시</text><text class="lc-curve__tick" x="108.2" y="198" text-anchor="middle">08시</text><text class="lc-curve__tick" x="170.5" y="198" text-anchor="middle">10시</text><text class="lc-curve__tick" x="232.8" y="198" text-anchor="middle">12시</text><text class="lc-curve__tick" x="295.0" y="198" text-anchor="middle">14시</text><text class="lc-curve__tick" x="357.2" y="198" text-anchor="middle">16시</text><text class="lc-curve__tick" x="419.5" y="198" text-anchor="middle">18시</text><text class="lc-curve__tick" x="481.8" y="198" text-anchor="middle">20시</text><text class="lc-curve__tick" x="544.0" y="198" text-anchor="middle">22시</text><polyline class="lc-curve__line" points="46.0,44.8 108.2,36.7 170.5,30.2 232.8,25.3 295.0,22.1 357.2,20.5 419.5,20.5 481.8,18.9 544.0,17.2"/><g class="lc-curve__pt"><title>06시: 81%</title><circle class="lc-curve__hit" cx="46.0" cy="44.8" r="11"/><circle class="lc-curve__dot" cx="46.0" cy="44.8" r="4"/></g><g class="lc-curve__pt"><title>08시: 86%</title><circle class="lc-curve__hit" cx="108.2" cy="36.7" r="11"/><circle class="lc-curve__dot" cx="108.2" cy="36.7" r="4"/></g><g class="lc-curve__pt"><title>10시: 90%</title><circle class="lc-curve__hit" cx="170.5" cy="30.2" r="11"/><circle class="lc-curve__dot" cx="170.5" cy="30.2" r="4"/></g><g class="lc-curve__pt"><title>12시: 93%</title><circle class="lc-curve__hit" cx="232.8" cy="25.3" r="11"/><circle class="lc-curve__dot" cx="232.8" cy="25.3" r="4"/></g><g class="lc-curve__pt"><title>14시: 95%</title><circle class="lc-curve__hit" cx="295.0" cy="22.1" r="11"/><circle class="lc-curve__dot" cx="295.0" cy="22.1" r="4"/></g><g class="lc-curve__pt"><title>16시: 96%</title><circle class="lc-curve__hit" cx="357.2" cy="20.5" r="11"/><circle class="lc-curve__dot" cx="357.2" cy="20.5" r="4"/></g><g class="lc-curve__pt"><title>18시: 96%</title><circle class="lc-curve__hit" cx="419.5" cy="20.5" r="11"/><circle class="lc-curve__dot" cx="419.5" cy="20.5" r="4"/></g><g class="lc-curve__pt"><title>20시: 97%</title><circle class="lc-curve__hit" cx="481.8" cy="18.9" r="11"/><circle class="lc-curve__dot" cx="481.8" cy="18.9" r="4"/></g><g class="lc-curve__pt"><title>22시: 98%</title><circle class="lc-curve__hit" cx="544.0" cy="17.2" r="11"/><circle class="lc-curve__dot" cx="544.0" cy="17.2" r="4"/></g></svg>

??? note "시각별 값"

    | 06시 | 08시 | 10시 | 12시 | 14시 | 16시 | 18시 | 20시 | 22시 |
    |--:|--:|--:|--:|--:|--:|--:|--:|--:|
    | 81% | 86% | 90% | 93% | 95% | 96% | 96% | 97% | 98% |

## 관련 문서

- [생명체 전체 비교](index.md)
- [감지·추격](detection.md)
- [체력·공격·상태](combat.md)
