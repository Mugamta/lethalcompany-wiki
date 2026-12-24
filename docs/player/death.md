# 사망과 시체

플레이어가 죽을 때 정해지는 **사망 원인**과 **시체 (Body) 모양**, 시체를 보고 원인을 알아내는 방법입니다.
코드(`PlayerControllerB.KillPlayer`, `SpawnDeadBody`, `DeadBodyInfo`)와 게임 에셋을 직접 확인했습니다.

## 시체로 원인 알아내기

### 스캔하기

시체를 **스캔(우클릭)** 하면 이름과 사망 원인이 뜹니다.

```
Body of [이름]
Cause of death: Mauling
```

- 스캔 (Scan) 거리는 **2~10m**이고 시야가 필요합니다(시체 프리팹의 `ScanNodeProperties`).
- 원인은 영어 이름 그대로 나옵니다. 뜻은 [아래 표](#사망-원인-목록)에 있습니다.
- 몬스터 이름은 나오지 않습니다. 같은 `Mauling`이라도 광대·눈 없는 개·썸퍼 등 여럿일 수 있습니다.
    - 이럴 때는 [시체 모양](#시체-모양)과 [핏자국](#피와-소리)으로 좁힙니다.

### 하루 끝 결과 화면

이륙 뒤 결과 화면에서 죽은 사람 옆 아이콘은 두 가지입니다(`HUDManager`).

| 아이콘 | 조건 |
|---|---|
| 실종 (Missing) | 원인이 `Abandoned`, 즉 이륙할 때 함선 밖에 남음 |
| 사망 (Deceased) | 그 밖의 모든 죽음 |

결과 화면에는 원인이 나오지 않습니다.

## 사망 원인 목록

`CauseOfDeath` 값과, 코드에서 그 원인을 쓰는 곳입니다.

| 스캔 표시 | 뜻 | 원인이 되는 것 |
|---|---|---|
| `Unknown` | 알 수 없음 | [유령 소녀](../creatures/ghost-girl.md), [하이그로디어](../creatures/hygrodere.md), [개코 매](../creatures/baboon-hawk.md), [육지 레비아탄](../creatures/earth-leviathan.md), 맵 밖으로 떨어짐, [회사 창구 괴물](../moons/company.md) |
| `Bludgeoning` | 둔기 | 다른 플레이어에게 맞음(삽·정지 표지판 등) |
| `Gravity` | 추락 | [낙하 피해 (Fall damage)](index.md#낙하-피해), [시설 구덩이](index.md#시설-구덩이-낙사-판정), [제트팩](../items/jetpack.md) 충돌, 불타 쓰러지는 [숲지기](../creatures/forest-keeper.md)에 깔림 |
| `Blast` | 폭발 | [지뢰](../traps/index.md), [벼락](../environment/index.md#벼락), [올드 버드](../creatures/old-bird.md) 미사일, [섬광탄](../items/stun-grenade.md), [크루저](../items/cruiser.md) 폭발 |
| `Strangulation` | 목 졸림 | [브래컨](../creatures/bracken.md), [코일헤드](../creatures/coil-head.md), [가면 쓴 사람](../creatures/masked.md) |
| `Suffocation` | 질식 | [올가미 벼룩](../creatures/snare-flea.md), [늪](../environment/index.md#늪), [저주받은 가면](../creatures/masked.md)을 씀, [제초제](../items/weed-killer.md) 치료 피해(감염자에게 뿌림), [시체 증식](../creatures/cadaver.md#발아)으로 터짐 |
| `Mauling` | 물어뜯김 | [광대](../creatures/jester.md), [눈 없는 개](../creatures/eyeless-dog.md), [썸퍼](../creatures/thumper.md), [벙커 거미](../creatures/bunker-spider.md), [비축 벌레](../creatures/hoarding-bug.md), [맨이터](../creatures/maneater.md), [포자 도마뱀](../creatures/spore-lizard.md), [납치범 여우](../creatures/kidnapper-fox.md), [시체꽃](../creatures/cadaver-bloom.md) |
| `Gunshots` | 총상 | [터렛](../traps/index.md), [산탄총](../items/shotgun.md)(호두까기 인형이 쏜 것 포함) |
| `Crushing` | 깔림 | [천장 가시](../traps/index.md), [숲지기](../creatures/forest-keeper.md)에게 먹힘, [올드 버드](../creatures/old-bird.md)에게 밟힘, [크루저](../items/cruiser.md)에 치임, 운석 (Meteor), 아터피스 차고 문 |
| `Drowning` | 익사 | [물](../environment/index.md#물)에서 숨이 다함, 회사 위성의 바다에 빠짐 |
| `Abandoned` | 버려짐 | 이륙할 때 함선 밖에 남음 |
| `Electrocution` | 감전 | [회로 벌](../creatures/circuit-bees.md), 전기의자(함선 가구) |
| `Kicking` | 걷어차임 | [호두까기 인형](../creatures/nutcracker.md) 발차기 |
| `Burning` | 불탐 | [올드 버드](../creatures/old-bird.md)에게 잡힘(화염 방사) |
| `Stabbing` | 찔림 | [집사](../creatures/butler.md), [위장 말벌](../creatures/mask-hornets.md), [거대 딱따구리](../creatures/giant-sapsucker.md) |
| `Fan` | 팬 | 공장 (Facility) 정문 (Main entrance) 방의 [팬](../environment/interiors.md) |
| `Inertia` | 관성 | [크루저](../items/cruiser.md)를 탄 채 세게 부딪힘 |
| `Snipping` | 잘림 | [이발사](../creatures/barber.md) |
| `Scratching` | 할퀴어짐 | [페이오파](../creatures/feiopar.md) |

- 피해로 죽으면 **마지막으로 받은 피해**의 원인이 남습니다.
- 원인을 따로 넘기지 않는 피해는 `Unknown`이 됩니다. 하이그로디어·개코 매가 여기에 속합니다.

## 시체 모양

죽을 때 시체 프리팹 번호(`deathAnimation`)가 함께 정해집니다. 프리팹은 `StartOfRound.playerRagdolls`에 12개 있습니다.

| 번호 | 시체 | 모양 | 이렇게 죽으면 |
|--:|---|---|---|
| 0 | 보통 | 멀쩡한 몸 | 아래에 없는 모든 죽음 |
| 1 | 머리 터짐 | 머리가 날아감 | [유령 소녀](../creatures/ghost-girl.md), 공장 [팬](../environment/interiors.md) |
| 2 | 스프링 | 머리 대신 용수철 | [코일헤드](../creatures/coil-head.md) |
| 3 | 감전 | 감전된 몸 | [회로 벌](../creatures/circuit-bees.md), 전기의자 (Electric chair) |
| 4 | 희극 가면 (Comedy) | 웃는 가면을 쓴 몸 | 희극 [가면](../creatures/masked.md)을 씀 |
| 5 | 비극 가면 (Tragedy) | 우는 가면을 쓴 몸 | 비극 [가면](../creatures/masked.md)을 씀 |
| 6 | 탄 시체 | 까맣게 탐 | [올드 버드](../creatures/old-bird.md)에게 잡힘, [크루저](../items/cruiser.md) 폭발, 운석 |
| 7 | 두 동강 | 몸이 반으로 잘림 | [이발사](../creatures/barber.md) |
| 8 | 머리 없음 | 머리가 없음 | [납치범 여우](../creatures/kidnapper-fox.md), [시체꽃](../creatures/cadaver-bloom.md)에게 맞음 |
| 9 | 조각 | 팔·다리·몸통·살점이 흩어짐 | [거대 딱따구리](../creatures/giant-sapsucker.md) |
| 10 | 할퀸 자국 | 할퀴어진 몸 | [페이오파](../creatures/feiopar.md) |
| 11 | 꽃 | 꽃이 핀 몸 | [시체꽃](../creatures/cadaver-bloom.md)을 죽임 |

- 이름은 프리팹 이름(`PlayerRagdollHeadBurst`, `PlayerRagdollSpring` 등)에서 옮겼습니다.
    - 모양 설명은 이름을 보고 쓴 것이고, 게임 안에서는 확인하지 않았습니다.
- 1·2·7번은 머리(또는 윗부분)가 **따로 떨어져 날아갑니다**(`detachedHead`).

!!! warning "조각 시체(9번)는 주울 수 없음"
    거대 딱따구리에게 죽으면 시체 대신 조각만 흩어집니다. 이 프리팹에는 `DeadBodyInfo`도, 스캔 노드도, 주울 수 있는 물건(`RagdollGrabbableObject`)도 없습니다.
    그래서 **스캔도, 회수도 안 되고**, [사망 벌금](../ship/economy.md#사망-벌금)은 시체를 못 가져온 것(20%)으로 칩니다.

    - 딱따구리 쪼기는 시체 모양 9번으로 피해를 줍니다(`GiantKiwiAI`: `DamagePlayer(10, …, Stabbing, 9)`).
    - `SpawnDeadBody`는 9번을 따로 처리합니다. `DeadBodyInfo`가 없으면 이름·사망 원인을 적지 않고, 플레이어의 시체(`deadBody`)로도 등록하지 않습니다.
    - 벌금은 함선 안에 있는 `DeadBodyInfo`만 회수로 셉니다(`StartOfRound.GetBodiesInShip`).

    코드로 확인했고, 게임 안에서는 확인하지 않았습니다.

### 원인 + 모양으로 범인 좁히기

같은 원인이라도 시체 모양이 다르면 구별할 수 있습니다.

| 스캔 원인 | 시체 | 범인 |
|---|---|---|
| `Unknown` | 머리 터짐 | 유령 소녀 |
| `Unknown` | 보통 | 하이그로디어, 개코 매, 회사 창구 괴물 |
| `Strangulation` | 스프링 | 코일헤드 |
| `Strangulation` | 보통 | 브래컨 |
| `Mauling` | 머리 없음 | 납치범 여우, 시체꽃 |
| `Mauling` | 보통 (피투성이) | 광대, 눈 없는 개, 썸퍼, 벙커 거미, 비축 벌레, 맨이터, 포자 도마뱀 |
| `Electrocution` | 감전 | 회로 벌, 전기의자 |
| `Crushing` | 탄 시체 | 운석 |
| `Crushing` | 보통 | 천장 가시, 올드 버드 밟기, 크루저에 치임, 아터피스 차고 문 |
| `Blast` | 탄 시체 | 크루저 폭발 |
| `Blast` | 보통 | 지뢰 (Landmine), 벼락 (Lightning), 올드 버드 미사일, 섬광탄 |
| `Burning` | 탄 시체 | 올드 버드에게 잡힘 |
| `Suffocation` | 꽃 | 시체 증식으로 터진 사람 (시체꽃을 죽이면 생김) |
| `Suffocation` | 보통 | 올가미 벼룩, 제초제 치료 피해 |
| `Stabbing` | 보통 | 집사, 위장 말벌 |
| `Fan` | 머리 터짐 | 공장 팬 |

몬스터가 시체로 무엇을 하는지(감기·먹기·끌고 가기)로도 알 수 있습니다. [시체를 다루는 몬스터](#시체를-다루는-몬스터)를 보세요.

## 시체가 남지 않는 죽음

다음은 시체를 만들지 않습니다(`spawnBody: false`). 스캔할 것도, 회수할 것도 없습니다.

| 죽음 | 원인 |
|---|---|
| [육지 레비아탄](../creatures/earth-leviathan.md)에게 먹힘 | `Unknown` |
| [숲지기](../creatures/forest-keeper.md)에게 먹힘 | `Crushing` |
| [가면 쓴 사람](../creatures/masked.md)에게 잡힘 | `Strangulation` (시체 대신 가면 쓴 사람이 됨) |
| [시체 증식](../creatures/cadaver.md#발아)으로 터짐 | `Suffocation` (시체 대신 시체꽃이 생김) |
| [늪](../environment/index.md#늪)에 가라앉음 | `Suffocation` |
| 시설 안에서 [맵 밖으로 떨어짐](index.md#맵-밖으로-떨어지면) | `Unknown` |
| 회사 위성의 바다에 빠짐 | `Drowning` |
| 높이 −600 아래로 떨어짐 | `Gravity` |
| 이륙할 때 함선 밖에 남음 | `Abandoned` |

- 시체가 안 남으면 들고 있던 아이템도 **함께 사라집니다**(호스트가 디스폰).
    - 예외: 시체 증식으로 터질 때는 아이템을 바닥에 떨어뜨립니다(`setOverrideDropItems`).

### 잠깐 생겼다 사라지는 시체

| 죽음 | 어떻게 되나 |
|---|---|
| [저주받은 가면](../creatures/masked.md)을 씀 | 가면 쓴 시체(4·5번)가 생겼다가, 가면 쓴 사람이 생기면 사라짐 |
| [시체꽃](../creatures/cadaver-bloom.md) | 시체꽃을 죽이면 그 자리에 꽃 시체(11번)가 생김. 주워서 회수할 수 있음 |
| [회사 창구 괴물](../moons/company.md) | 시체를 촉수로 잡고 있다가 숨김(`SetActive(false)`) |

## 피와 소리

### 피

| 원인 | 시체가 피투성이 (`MakeCorpseBloody`) |
|---|---|
| `Bludgeoning`, `Mauling`, `Gunshots` | O |
| 그 밖 | X |

- 죽기 전에 몸에 묻어 있던 피 자국은 원인과 상관없이 시체에 그대로 옮겨집니다.
- 모든 시체 프리팹이 `bodyBleedingHeavily`라서, 시체가 **1m 움직일 때마다 바닥에 피를 떨어뜨립니다**.
    - 시체 하나에 최대 30번입니다.
    - 몬스터가 끌고 간 시체는 핏자국을 따라가면 찾을 수 있습니다.

### 소리

| 시체 | 소리 |
|---|---|
| `Gravity`로 죽음 | 떨어져 죽는 소리 |
| `Crushing`으로 죽음 | 깔려 죽는 소리 |
| 머리 터짐(1번), 스프링(2번) | 프리팹에 붙은 죽는 소리 |

- 이 소리들은 근처 **무전기로도 전해집니다**(`WalkieTalkie.TransmitOneShotAudio`).

## 그 밖의 동작

- **익사한 시체**는 물 위로 떠오릅니다. 함선에 들어오면 멈춥니다.
- **시체를 처음 보면** 공포 수치가 오릅니다. 시체 하나마다 한 번만 오릅니다.
    - 10m 안이면 0.9, 그보다 멀면 0.55입니다.
- **떨어진 시체**는 2번까지 원래 자리로 돌아옵니다. ([맵 밖으로 떨어지면](index.md#맵-밖으로-떨어지면))
- **함선 안에 있으면 회수**로 칩니다. 들고 함선 안에 서 있어도 됩니다(`DeadBodyInfo.isInShip`).
    - 벌금은 [사망 벌금](../ship/economy.md#사망-벌금)에 있습니다.
- [순간이동기](../ship/index.md)로 시체를 데려올 수 있습니다. 몬스터가 물고 있으면 안 됩니다.

### 시체 증식과 시체 모양

[시체 증식](../creatures/cadaver.md) 감염 35% 넘게 죽으면 시체 대신 [시체꽃](../creatures/cadaver-bloom.md)이 생깁니다.
다만 아래처럼 죽으면 생기지 않습니다(`CadaverGrowthAI.OnLocalPlayerDie`).

- 시체가 안 남는 죽음
- 이발사(두 동강, 7번)
- 거대 딱따구리(조각, 9번)
- 눈 없는 개

## 시체를 다루는 몬스터

| 몬스터 | 시체로 하는 일 |
|---|---|
| [브래컨](../creatures/bracken.md) | 끌고 감 |
| [벙커 거미](../creatures/bunker-spider.md#공격과-시체) | 거미줄로 감아 천장에 매닮 |
| [썸퍼](../creatures/thumper.md) | 2.75초 동안 먹음 |
| [광대](../creatures/jester.md) | 2초쯤 물고 있다가 놓음 |
| [비축 벌레](../creatures/hoarding-bug.md) | 바닥에 놓인 시체를 둥지로 가져감 |
| [거대 딱따구리](../creatures/giant-sapsucker.md) | 5m 안의 시체를 쫌 |

## 코드 참고

- 원인: `enum CauseOfDeath` (0 `Unknown` ~ 18 `Scratching`)
- 죽이기: `PlayerControllerB.KillPlayer(bodyVelocity, spawnBody, causeOfDeath, deathAnimation)`, 피해로 죽을 때는 `DamagePlayer(..., causeOfDeath, deathAnimation)`
- 시체 만들기: `PlayerControllerB.SpawnDeadBody` → `StartOfRound.playerRagdolls[deathAnimation]`
- 시체 정보: `DeadBodyInfo.causeOfDeath`, `isInShip`, `detachedHead`, `bodyBleedingHeavily`
- 함정 판정의 원인·모양은 `KillLocalPlayer`의 프리팹 값입니다. 구덩이는 `Gravity`/0번, 공장 팬은 `Fan`/1번, 운석은 `Crushing`/6번, 회사 바다는 `Drowning`/시체 없음.
