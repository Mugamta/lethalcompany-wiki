# 리썰 컴퍼니 메커니즘 위키

**Lethal Company**의 숨은 규칙을 정리한 한국어 위키입니다.

- 게임 코드(`Assembly-CSharp.dll`)와 게임 에셋을 직접 읽어서 확인했습니다.
- "대충 이렇다더라"가 아니라 **코드에 적힌 숫자와 조건**을 모읍니다.

<div class="grid cards" markdown>

- :material-dice-multiple: **[랜덤 같지만 규칙이 있는 것들](hidden-rules.md)**
  운처럼 보이지만 알고 있으면 피하거나 이용할 수 있는 규칙 모음
- :material-rocket-launch: **[함선](ship/index.md)**
  모니터, 터미널 (Terminal), 배터리 충전기, 문 유압장치, 순간이동기 (Teleporter), 회사 매입률 (Buying rate)·할당량 (Quota)·해고 (Fired), 배송
- :material-earth: **[위성](moons/index.md)**
  위성별 몬스터 희귀도·파워 (Power level)·시간대별 스폰 확률, 폐기물 (Scrap) 목록, 스폰 규칙
- :material-weather-lightning-rainy: **[기상](weather/index.md)**
  비 (Rainy), 뇌우 (Stormy), 안개 (Foggy), 홍수 (Flooded), 일식 (Eclipsed)의 효과와 날씨가 정해지는 방식
- :material-treasure-chest: **[폐기물](scrap/index.md)**
  가격 범위, 무게 (Weight), 양손, 전도성 (Conductive), 배터리, 상호작용
- :material-skull: **[생명체](creatures/index.md)**
  체력 (Health)·처치 여부, 공격력·간격, 이동속도, 행동, 파워, 등장 위성과 시간대
- :material-alert: **[함정](traps/index.md)**
  증기 누출, 지뢰 (Landmine), 터렛 (Turret), 천장 덫 (Spike trap), 위성별 함정 개수
- :material-waves: **[환경 요소](environment/index.md)**
  늪 (Quicksand), 물(익사), 벼락 (Lightning), 은폐 수풀, 무너지는 다리
- :material-account-hard-hat: **[플레이어](player/index.md)**
  체력, 낙하 피해 (Fall damage), 맵 밖 추락, 스태미나 (Stamina), 이동속도, 정신 불안 (Insanity), 스캔 (Scan), 채팅, 하루 끝 칭호, 포자 감염

</div>

## 이 위키의 원칙

!!! info "표기 규칙"
    - **IL 확인** = 게임 DLL의 메서드 본문(IL)을 직접 읽어서 확인한 내용입니다.
    - **에셋 값 / 프리팹 값 / 씬 값** = 코드가 아니라 유니티 에셋에 저장된 값입니다.
      게임 파일(`sharedassets*.assets`, `level*`)을 직접 읽었습니다.
    - **호스트만** = 방장 컴퓨터에서만 계산하고 다른 플레이어에게 보내지 않는 값입니다.
    - 시각은 게임 안 시계 기준, 거리는 미터(m)입니다.

- **확인 시점**: 2026년 11월 최신 버전(Unity 2022.3.62f2). 업데이트로 바뀔 수 있습니다.
- **바닐라 기준**: 모드 몬스터·아이템은 다루지 않습니다.
- **이름**: 한국어 패치 이름을 따르고, 영어 이름을 괄호로 붙입니다.
    - 자기 문서가 있는 것(몬스터·아이템·위성 등)은 그 문서 제목에만 붙입니다.
    - 나머지 용어는 문서마다 처음 나올 때 붙입니다.

## 자주 쓰는 용어

시드 (`randomMapSeed`)
:   레벨마다 정해지는 정수입니다. 모든 클라이언트가 같은 값을 받습니다.

    게임은 `System.Random(시드 + 고정값)`으로 용도별 난수를 만듭니다.
    그래서 **같은 시드면 같은 결과**가 나오는 것이 많습니다. (폐기물 배치, 증기 밸브 시각, 실내 안개, 늪 위치 등)

    착륙할 때 로딩 화면에 `Random seed: 숫자`로 나옵니다. 이 숫자로 [그날의 던전과 폐기물 개수를 계산](moons/seed.md)할 수 있습니다.

호스트 / 클라이언트
:   방장 컴퓨터가 서버입니다.
    몬스터 스폰, 대부분의 몬스터 AI, 금속 벼락 같은 판정은 호스트에서만 하고 결과만 보냅니다.

`normalizedTimeOfDay`
:   하루를 0~1로 나타낸 시각입니다. 0 = 06:00, 1 = 24:00.
    0.63(약 17:20)부터 해 질 녘입니다.

`currentDayTime`
:   하루 시작부터 흐른 게임 초(하루 1080초). 벤트 (Vent) 스폰 시각이 이 단위입니다.

파워 (`PowerLevel`)
:   몬스터마다 정해진 무게. 위성마다 실내·외부·주간 최대 파워가 있고, 그 안에서만 스폰됩니다.
