# 산탄총 (Shotgun)

**Shotgun** · 폐기물 (가치 60)

상점에서는 팔지 않습니다. [호두까기 인형](../creatures/nutcracker.md)을 처치하면 떨어뜨립니다.
스크립트는 `ShotgunItem`입니다.

## 기본 정보

| 항목 | 값 |
|---|---|
| 가치 | 60 |
| 무게 (Weight) | 16 lb |
| 장탄 | **2발** |
| 탄약 | 산탄 (`GunAmmo`, 폐기물 아님, 무게 0) |
| 얻는 법 | 호두까기 인형 처치 → 산탄총 + 산탄 2발 |

## 조작

| 키 | 동작 |
|---|---|
| 좌클릭 | 발사. 안전장치가 켜져 있으면 딸깍 소리만 남. 빈 총이면 장전 |
| **Q** | 안전장치 켜기/끄기 |
| **E** | 장전 (2발 미만일 때) |

- 장전하려면 인벤토리(전용 칸 포함)에 **산탄**이 있어야 합니다. 한 번에 1발씩, 산탄 아이템 하나를 씁니다.
- 1발 장전에 약 **2.65초**가 걸립니다(0.3 + 0.95 + 0.95 + 0.45초).
- 세이브를 불러오면 장탄 수는 남고, **안전장치는 켜진 상태**로 시작합니다.

## 오발

**안전장치를 꺼 두면 저절로 발사될 수 있습니다.** 안전장치가 켜져 있으면 오발이 없습니다.

| 경우 | 확률 |
|---|---|
| 안전장치를 끈 채 오래 둠 | 30초 뒤부터 판정마다 **4%** |
| 안전장치를 끈 채 떨어뜨림 | 처음 바닥에 닿을 때 **5%** |

- **판정 간격**: 첫 판정은 30초 뒤입니다. 그 뒤로는 5% 확률로 2초 뒤, 나머지는 28~50초 뒤에 다음 판정을 합니다.
- 손에 들고 있을 때도, 바닥에 놓여 있을 때도 판정합니다. 주머니(인벤토리)에 넣어 두면 판정하지 않습니다.
- 궤도에서는 오발하지 않습니다. 탄이 없거나 장전 중이어도 오발하지 않습니다.
- 오발한 총알도 일반 발사와 똑같이 사람과 몬스터를 맞힙니다.

## 맞히기

### 플레이어

총구 정면에서 **좌우 30°씩**(합쳐서 60°) 안이고, 총구와 사이에 벽이 없어야 맞습니다. 위에서 내려다본 그림입니다.

<svg class="lc-range" style="max-width:400px" viewBox="0 0 440 400" role="img" aria-label="플레이어 판정 부채꼴: 총구 정면 좌우 30도씩, 15m 안 피해 100, 23m 안 40, 30m 안 20"><path class="lc-range__z lc-range__z3" d="M289.02,62 L361.77,20 A360,360 0 0 1 361.77,380 L289.02,338 A276,276 0 0 0 289.02,62 Z"><title>23~30m: 피해 20</title></path><path class="lc-range__z lc-range__z2" d="M205.88,110 L289.02,62 A276,276 0 0 1 289.02,338 L205.88,290 A180,180 0 0 0 205.88,110 Z"><title>15~23m: 피해 40</title></path><path class="lc-range__z lc-range__z1" d="M50,200 L205.88,110 A180,180 0 0 1 205.88,290 Z"><title>15m 안: 피해 100</title></path><line class="lc-range__axis" x1="50" y1="200" x2="420" y2="200"/><path class="lc-range__axis" d="M84.64,180 A40,40 0 0 1 84.64,220"/><text class="lc-range__tick" x="96" y="186">30°</text><text class="lc-range__tick" x="96" y="226">30°</text><text class="lc-range__val" x="150" y="194" text-anchor="middle">100</text><text class="lc-range__val" x="278" y="194" text-anchor="middle">40</text><text class="lc-range__val" x="370" y="194" text-anchor="middle">20</text><text class="lc-range__tick" x="205.88" y="100" text-anchor="middle">15m</text><text class="lc-range__tick" x="289.02" y="52" text-anchor="middle">23m</text><text class="lc-range__tick" x="361.77" y="12" text-anchor="middle">30m</text><circle class="lc-range__gun" cx="50" cy="200" r="5"/><text class="lc-range__tick" x="50" y="230" text-anchor="middle">총구</text></svg>

| 거리 | 피해 |
|---|--:|
| 15m 안 | 100 |
| 23m 안 | 40 |
| 30m 안 | 20 |

- **쏜 사람 자신은 맞지 않습니다.**
- 맞을지는 각 플레이어가 자기 화면에서 판정합니다.
- 15m 안에서 총소리를 들으면 귀가 멍해집니다(16초에 한 번까지).

### 몬스터

| 거리 | 피해 |
|---|--:|
| 3.7m 안 | 5 |
| 6m 안 | 3 |
| 그 밖 | 2 |

위에서 내려다본 그림입니다. 오른쪽이 총구 정면입니다. 거리는 총구에서 몬스터 몸 표면의 맞은 지점까지입니다.

<svg class="lc-range" viewBox="0 0 560 265" role="img" aria-label="몬스터 판정 범위: 총구 10m 뒤부터 10m 앞까지, 폭 10m 캡슐. 총구에서 3.7m 안 피해 5, 6m 안 3, 그 밖 2. 맨 뒤 반경 5m 구에 처음부터 겹친 몬스터는 제외"><defs><clipPath id="lc-shotgun-cap"><rect x="30" y="30" width="500" height="200" rx="100"/></clipPath></defs><rect class="lc-range__z lc-range__z3" x="30" y="30" width="500" height="200" rx="100"><title>6m 밖: 피해 2</title></rect><g clip-path="url(#lc-shotgun-cap)"><circle class="lc-range__z lc-range__z2" cx="330" cy="130" r="120"><title>3.7~6m: 피해 3</title></circle><circle class="lc-range__z lc-range__z1" cx="330" cy="130" r="74"><title>3.7m 안: 피해 5</title></circle></g><circle class="lc-range__skip" cx="130" cy="130" r="100"><title>처음부터 이 구에 겹쳐 있던 몬스터는 안 맞음</title></circle><line class="lc-range__axis" x1="30" y1="130" x2="545" y2="130"/><text class="lc-range__tick" x="130" y="112" text-anchor="middle">이미 겹쳐 있으면 제외</text><text class="lc-range__val" x="370" y="124" text-anchor="middle">5</text><text class="lc-range__val" x="428" y="124" text-anchor="middle">3</text><text class="lc-range__val" x="490" y="124" text-anchor="middle">2</text><circle class="lc-range__gun" cx="330" cy="130" r="5"/><text class="lc-range__tick" x="130" y="252" text-anchor="middle">−10m</text><text class="lc-range__tick" x="330" y="252" text-anchor="middle">총구</text><text class="lc-range__tick" x="404" y="252" text-anchor="middle">3.7m</text><text class="lc-range__tick" x="452" y="252" text-anchor="middle">6m</text><text class="lc-range__tick" x="530" y="252" text-anchor="middle">+10m</text></svg>

- 총구 10m **뒤**에서 5m 앞까지, 반경 5m 구를 쓸어서 찾습니다. 그래서 옆이나 뒤쪽 몬스터도 맞을 수 있습니다. ([산탄총 판정 범위](../creatures/combat.md#산탄총-판정-범위))
- 한 몬스터는 한 번만 맞습니다. 피해는 쏜 사람 컴퓨터에서만 계산합니다.

## 소리

- 발사음은 몬스터가 못 듣습니다. ([소리](../creatures/noise.md))
- 안전장치 소리와 발사음은 무전기로 전달됩니다.

## 관련 문서

- [호두까기 인형](../creatures/nutcracker.md#산탄총)
- [플레이어 무기](../creatures/combat.md#플레이어-무기)
- [몬스터·특수 폐기물](../scrap/index.md#몬스터특수-폐기물)
