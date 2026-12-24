# 몬스터 이동 경로·지형

몬스터가 끊긴 길, 구덩이, 기어가는 공간 같은 지형을 지나갈 수 있는지 정리했습니다.
값은 코드와 게임 에셋(타일 프리팹, 몬스터 프리팹)을 직접 읽어 확인했습니다.

## 요약

- 몬스터는 지형을 물리적으로 걷지 않고 **NavMesh(몬스터가 걷는 길)** 위로만 움직입니다. 그래서 구덩이에 빠지지 않습니다.
- 끊긴 곳은 그 자리에 **오프메시 링크**(끊긴 두 지점을 잇는 연결)가 놓여 있어야만 건넙니다. 없으면 돌아갑니다.
- 좁은 곳은 **영역(area)** 으로 표시돼 있고, 몬스터마다 지나갈 수 있는 영역이 다릅니다.

## NavMesh 만드는 방식

시설(던전)은 매일 생성이 끝나면 그 자리에서 NavMesh를 새로 굽습니다(`RoundManager.BakeDunGenNavMesh`).

에이전트 타입은 **하나뿐**이라 모든 몬스터가 같은 NavMesh를 씁니다.

| 항목 | 값 |
|---|--:|
| 반경 | 0.35m |
| 높이 | 1.0m |
| 넘을 수 있는 턱 | 0.8m |
| 최대 경사 | 약 56° |
| 자동 뛰어내리기 (`ledgeDropHeight`) | 0 (없음) |
| 자동 건너뛰기 (`maxJumpAcrossDistance`) | 0 (없음) |

- 높이 1m만 되면 길로 잡히므로 덩치 큰 몬스터도 같은 길을 씁니다.
    - 덩치로 막는 일은 [영역](#영역-기어가는-공간-등)이 대신합니다.
- 뛰어내리기나 건너뛰기 연결은 자동으로 생기지 않습니다. 끊긴 곳은 사람이 직접 놓은 링크가 있어야만 이어집니다.

## 오프메시 링크 (끊긴 길·구덩이)

시설 타일 프리팹에 `OffMeshLink`가 약 300개 있습니다. 대부분은 상자·선반·수레 위로 오르내리는 짧은 링크(1~3m)이고, 지형을 건너는 긴 링크는 아래와 같습니다.

| 지형 (타일) | 링크 |
|---|---|
| 공장 (Facility) 끊어진 캣워크 (`CatwalkTile2x1Split`) | 가운데 들보(`BeamCollider`)가 **몬스터 전용 영역**(`EnemiesOnly`)입니다. 캣워크와 들보 사이를 링크 10개(수평 1.5~4.4m)가 잇습니다. 몬스터는 들보를 타고 건넙니다. |
| 공장 큰 갈림길 (`LargeForkTileB`) | 점프 링크 18개, 최대 수평 6.5m. 일부는 한쪽 방향만 됩니다. |
| 동굴 긴 경사로 구덩이 (`CaveLongRampTile`) | `JumpOverPit` 링크. 수평 6.7m, 높이차 3.9m |
| 동굴 터널 (`TunnelSplit` 계열) | 수레·바위·상자 링크 각 20개 |
| 저택 (Mansion) 시작 방 (`ManorStartRoomSmall`) | 난간에서 뛰어내리는 링크 4개(8.5m 아래, 한쪽 방향) 등 30여 개 |
| 서재 (`LibraryTile`) | 최대 높이차 7.2m 링크 |

- 몬스터 프리팹은 모두 링크를 **자동으로 건넙니다**(`autoTraverseOffMeshLink`).
    - 점프 동작 없이 시작점에서 끝점까지 직선으로 미끄러지듯 이동합니다. [함선 지붕](../ship/index.md#함선-지붕)에 올라가는 것과 같은 방식입니다.
    - [코일헤드](coil-head.md)는 배회 중에는 직접 포물선(높이 0.6m, 0.5초)을 그리며 넘어갑니다.
- 링크마다 영역이 있습니다(대부분 `Walkable` 또는 `Jump`). 그 영역을 못 쓰는 몬스터는 그 링크를 못 씁니다.
- 구덩이의 [즉사 판정](../player/index.md#시설-구덩이-낙사-판정)은 플레이어만 검사합니다(`destroyEnemies` 꺼짐).
    - 몬스터는 NavMesh 밖으로 떨어지지 않으므로, 구덩이로 몬스터를 떨어뜨려 죽일 수는 없습니다.

## 영역 (기어가는 공간 등)

타일 안 특정 구역에 영역이 지정돼 있습니다(`NavMeshModifierVolume`, `NavMeshModifier`).

| 영역 | 어디 |
|---|---|
| `SmallSpace` | 서버실(`4x4ServerRoomTile`) 서버 랙 밑 기어가는 공간(`CrawlSpaceModifier`), 랙 밑을 잇는 `UnderServerRack` 링크. `Diagonal1Tile` 가운데 배관 밑 |
| `EnemiesOnly` | 끊어진 캣워크의 들보. **모든 몬스터가 항상 쓸 수 있습니다**(코드가 마스크에 강제로 넣음). |
| `Not Walkable` | 선반 주변, 동굴 갈림길 막힌 쪽, 광산 (Mineshaft) 엘리베이터 바닥 등. 길이 일부러 잘려 있습니다. |
| `Jump`, `Climb` | 링크에 붙는 영역. 실내는 대부분 `Jump`이고 `Climb`은 거의 없습니다(주로 함선 사다리·지붕). |

### 몬스터별 통과 여부

몬스터가 쓸 수 있는 영역은 프리팹의 영역 마스크(`NavMeshAgent` `m_WalkableMask`)에서 시작합니다. 거기에 `EnemyType.SizeLimit`으로 더 막습니다(`RoundManager.GetLayermaskForEnemySizeLimit`).

- `SizeLimit` = MediumSpaces → `SmallSpace`, `MediumSpace` 둘 다 막힘
- `SizeLimit` = SmallSpaces → `SmallSpace`만 막힘

**실내 몬스터**

| 몬스터 | SmallSpace (서버 랙 밑) | Jump 링크 | Climb 링크 |
|---|:-:|:-:|:-:|
| [브래컨](bracken.md) | ✗ | ○ | ○ |
| [광대](jester.md) | ✗ | ○ | ○ |
| [코일헤드](coil-head.md) | ✗ | ○ | ✗ |
| [호두까기 인형](nutcracker.md) | ✗ | ○ | ○ |
| [집사](butler.md) | ✗ | ○ | ○ |
| [늪지 점액괴어](gunkfish.md) | ✗ | ○ | ○ |
| [시체꽃](cadaver-bloom.md) | ✗ (`SizeLimit`) | ○ | ○ |
| [비축 벌레](hoarding-bug.md) | ○ | ○ | ○ |
| [썸퍼](thumper.md) | ○ | ○ | ✗ |
| [벙커 거미](bunker-spider.md) | ○ | ○ | ✗ |
| [하이그로디어](hygrodere.md) | ○ | **✗** | ✗ |
| [올가미 벼룩](snare-flea.md) | ○ | ○ | ○ |
| [포자 도마뱀](spore-lizard.md) | ○ | ○ | ○ |
| [맨이터](maneater.md) | ○ | ○ | ○ |
| [유령 소녀](ghost-girl.md) | ○ | ○ | ○ |
| [가면 쓴 사람](masked.md) | ○ | ○ | ○ |
| [이발사](barber.md) | ○ | ○ | ○ |

- 하이그로디어는 실내 몬스터 중 유일하게 `Jump` 링크를 못 씁니다.
    - 점프 링크로만 이어진 곳(동굴 구덩이 등)은 못 건넙니다.
- 브래컨이나 코일헤드에게 쫓길 때 서버 랙 밑으로 기어가면 그 길로는 못 따라옵니다.
    - 다른 길로 돌아올 수는 있습니다.

**바깥 몬스터** (함선 지붕 영역은 [함선 지붕](../ship/index.md#함선-지붕) 참고)

| 몬스터 | 막힌 영역 |
|---|---|
| [숲지기](forest-keeper.md) | SmallSpace, MediumSpace, Climb |
| [올드 버드](old-bird.md) | SmallSpace, MediumSpace |
| [눈 없는 개](eyeless-dog.md) | SmallSpace, Climb |
| [납치범 여우](kidnapper-fox.md) | SmallSpace, Climb |
| [육지 레비아탄](earth-leviathan.md) | Jump, SmallSpace, MediumSpace, Climb |
| [개코 매](baboon-hawk.md) | SmallSpace, MediumSpace (`SizeLimit`) |

- `Elevator`(광산 엘리베이터), `Water`(물), `Trap`(비용 3이라 되도록 피함) 영역도 같은 방식으로 몬스터마다 막히거나 열립니다.

!!! note "확인 범위"
    링크 길이는 부모 계층의 위치·회전·크기를 반영해 계산한 대략의 값입니다.
    링크 위를 지나는 모습이나 서버 랙 밑 통과 여부는 게임 안에서 확인하지 않았습니다.
