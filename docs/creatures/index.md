# 생명체

시설 안팎에 나오는 몬스터를 정리했습니다.

| 문서 | 내용 |
|---|---|
| [감지·추격](detection.md) | 시야각·거리, 추격 시작·종료 조건 |
| [소리와 눈 없는 개](noise.md) | 소리 범위·크기, 개가 바로 분노하는 거리 |
| [체력 (Health)·공격·상태](combat.md) | 무기 피해, 처치 불가 판정, 기절 (Stun), 상태 번호 |
| [시체 증식](cadaver.md) | 감염 진행, 치료, 퍼짐 |
| [몬스터별 문서](#능력치) | 아래 표에서 이름을 누르면 그 몬스터만 모은 문서로 갑니다 |
| [몬스터 스폰](../moons/spawning.md) | 파워 (Power level), 시간당 마릿수, 벤트 (Vent) |

## 표 읽는 법

체력
:   프리팹 `EnemyAI.enemyHP`입니다.

    - 삽 한 번 = 1, 산탄총 = 거리에 따라 2~5 ([무기](combat.md#플레이어-무기))
    - **불가** = 처치할 수 없음. `canDie`가 꺼져 있거나 맞는 처리(`HitEnemy`)가 없습니다.
    - 늪지 점액괴어(\*)는 체력이 0 **미만**이 되어야 죽습니다.

공격력 · 간격
:   플레이어에게 주는 피해와, 다시 공격하기까지 기다리는 시간입니다(IL 확인).

    - 플레이어 체력은 100입니다.
    - **즉사** = 피해와 상관없이 바로 죽임(`KillPlayer`)

이동속도
:   코드가 상태마다 넣는 최대 속도(m/s)입니다.
    비교: 플레이어 걷기 4.6, 빈손 달리기 약 10.4.

파워 · 최대
:   위성의 최대 파워 안에서만 스폰되고, 한 레벨에 최대 수를 넘지 않습니다.

레이더 점 (몬스터 문서)
:   함선 모니터에 보이는 빨간 점의 지름(m)입니다. 플레이어 점은 1.65입니다.
    전체 비교는 [몬스터 점 크기](../ship/index.md#몬스터-점-크기)에 있습니다.

## 능력치

### 실내

| 몬스터 | 체력 | 공격력 | 간격 | 이동속도 | 파워 | 최대 |
|---|---|---|---|---|--:|--:|
| **[가면 쓴 사람](masked.md)** (Masked) | 4 | 즉사 | — | 걷기 3.8 · 달리기 7~8 | 1 | 10 |
| **[광대](jester.md)** (Jester) | 불가 | 즉사 | — | 5 · 튀어나온 뒤 0→18 | 3 | 1 |
| **[늪지 점액괴어](gunkfish.md)** (Backwater Gunkfish) | 4* | — | — | 0 → 5.5 · 위장 해제 돌진 | 0.5 | 6 |
| **[벙커 거미](bunker-spider.md)** (Bunker Spider) | 5 | 90 | 1초 | 4.25~5.04 | 2 | 1 |
| **[브래컨](bracken.md)** (Bracken) | 5 | 즉사 | — | 몰래 6 · 시체 (Body) 운반 4~9 · 분노 3→12 | 3 | 1 |
| **[비축 벌레](hoarding-bug.md)** (Hoarding Bug) | 3 | 30 (화났을 때) | 0.5초 | 6 · 분노 18 | 1 | 10 |
| **[시체 증식종](cadaver-growths.md)** (Cadaver Growths) | 불가 | 감염 | — | 0 (고정) | 2 | 1 |
| **[맨이터](maneater.md)** (Maneater) | 5 | 즉사 | — | 아기 2.5~6.25 · 성체 6 | 2 | 1 |
| **[썸퍼](thumper.md)** (Thumper) | 4 | 40 | 0.65초 | −3~16 (직선 가속) | 3 | 4 |
| **[올가미 벼룩](snare-flea.md)** (Snare Flea) | 3 | 10 (달라붙음) | 2초 | 0 → 5.2 (서서히) | 1 | 4 |
| **[유령 소녀](ghost-girl.md)** (Ghost Girl) | 불가 | 즉사 | — | 5.25 | 2 | 1 |
| **[이발사](barber.md)** (Barber) | 불가 | 즉사 | 1초 | 박자마다 점프 21 | 1 | 1 |
| **[집사](butler.md)** (Butler) | 8 | 10 · 기습 100 | 0.25초 | 3.5 · 추격 8.5 · 기습 최대 12.5 | 2 | 7 |
| **[코일헤드](coil-head.md)** (Coil-Head) | 불가 | 90 | 0.2초 | 14.5 (안 볼 때) | 1 | 5 |
| **[포자 도마뱀](spore-lizard.md)** (Spore Lizard) | 불가 | 20 | 1초 | 4 · 도망 최대 12 | 1 | 2 |
| **[하이그로디어](hygrodere.md)** (Hygrodere) | 3 | 35 | 0.25초 | 0.5 · 얌전할 때 최대 3 | 1 | 2 |
| **[호두까기 인형](nutcracker.md)** (Nutcracker) | 5 | 발차기 즉사 · 산탄총 100/40/20 | — | 5.5 · 조준 2.25 · 추격 7 | 1 | 10 |

### 외부

| 몬스터 | 체력 | 공격력 | 간격 | 이동속도 | 파워 | 최대 |
|---|---|---|---|---|--:|--:|
| **[개코 매](baboon-hawk.md)** (Baboon Hawk) | 4 | 20 | 0.5초 | 9~12 | 0.5 | 15 |
| **[눈 없는 개](eyeless-dog.md)** (Eyeless Dog) | 12 | 즉사 | — | 3.5 · 의심 4.5 · 추격 13~18 | 2 | 8 |
| **[숲지기](forest-keeper.md)** (Forest Keeper) | 38 | 즉사 | — | 5 · 추격 최대 7~8 | 3 | 3 |
| **[올드 버드](old-bird.md)** (Old Bird) | 불가 | 밟기 70/30 · 화염 · 미사일 | — | 걸음 11 · 돌진 35 | 3 | 20 |
| **[육지 레비아탄](earth-leviathan.md)** (Earth Leviathan) | 불가 | 즉사 | — | 4 | 2 | 3 |
| **[페이오파](feiopar.md)** (Feiopar) | 4 | 7 + 밀쳐냄 | 0.4초에 2번 (할퀴기마다) | 14~24 · 공격 23 | 2 | 6 |

### 주간

| 몬스터 | 체력 | 공격력 | 간격 | 이동속도 | 파워 | 최대 |
|---|---|---|---|---|--:|--:|
| **[거대 딱따구리](giant-sapsucker.md)** (Giant Sapsucker) | 28 | 10 | 0.12~0.37초 (쪼기마다) | 순찰 8 · 공격 12~18 | 4 | 1 |
| **[만티코일](manticoil.md)** (Manticoil) | 2 | 없음 | — | 5~19 | 1 | 16 |
| **[배회 메뚜기](roaming-locust.md)** (Roaming Locust) | 불가 | 없음 | — | — | 1 | 5 |
| **[튤립 뱀](tulip-snake.md)** (Tulip Snake) | 3 | 없음 (들어 올림) | — | 4.5~7 | 0.5 | 12 |
| **[회로 벌](circuit-bees.md)** (Circuit Bees) | 불가 | 10 · 체력 낮으면 즉사 | 0.4초 | 4 · 6 · 분노 10.3 | 1 | 6 |

### 은폐 수풀

| 몬스터 | 체력 | 공격력 | 간격 | 이동속도 | 파워 | 최대 |
|---|---|---|---|---|--:|--:|
| **[납치범 여우](kidnapper-fox.md)** (Kidnapper Fox) | 7 | 즉사 | — | (5~14) × 1.2 | 1 | 1 |

### 특수

| 몬스터 | 체력 | 공격력 | 간격 | 이동속도 | 파워 | 최대 |
|---|---|---|---|---|--:|--:|
| **[시체꽃](cadaver-bloom.md)** (Cadaver Bloom) | 4 | 30 | 0.65초 | 5~10 · 돌진 7~18 | 3 | 8 |
| **[위장 말벌](mask-hornets.md)** (Mask Hornets) | 불가 | 10 | 0.5초 | 3부터 가속 | 2 | 1 |

특수 몬스터는 희귀도로 뽑히지 않습니다.

- **시체꽃**: 시체 증식종 감염자가 터지거나, 감염 35% 넘게 죽으면 생깁니다.
- **위장 말벌**: 집사가 죽으면 나옵니다.

## 행동

자세한 감지 조건은 [감지·추격](detection.md)에 있습니다.

### 실내 {#행동-실내}

- **[가면 쓴 사람](masked.md)** (Masked): 플레이어 흉내. 시야 45°/60m. 붙잡히면 즉사
- **[광대](jester.md)** (Jester): 따라다니다 태엽을 감고 튀어나와 시설 안 아무나 추격
- **[늪지 점액괴어](gunkfish.md)** (Backwater Gunkfish): 늪 (Quicksand)·물속에 위장. 1.5m 안 접근이나 맞으면 돌진
- **[벙커 거미](bunker-spider.md)** (Bunker Spider): 거미줄을 치고 기다림. 시야 80°/15m
- **[브래컨](bracken.md)** (Bracken): 가장 가까운 사람에게 몰래 접근. 들키면 피하고, 몰리거나 마주 노려보면 분노
- **[비축 벌레](hoarding-bug.md)** (Hoarding Bug): 폐기물 (Scrap)을 둥지에 모음. 둥지 물건을 들거나 가까이 있으면 분노
- **[시체 증식종](cadaver-growths.md)** (Cadaver Growths): 방을 따라 퍼지며 식물이 있는 방 안의 플레이어를 감염
- **[맨이터](maneater.md)** (Maneater): 아기는 울며 관찰, 자라면 성체가 되어 추격
- **[썸퍼](thumper.md)** (Thumper): 시야 55°/60m에 보이면 추격, 직선에서 빨라짐
- **[올가미 벼룩](snare-flea.md)** (Snare Flea): 천장에 붙어 있다가 바로 밑을 지나가면 떨어져 머리에 달라붙음
- **[유령 소녀](ghost-girl.md)** (Ghost Girl): 한 명만 홀림. 그 사람에게만 보임. 여러 번 보면 추격
- **[이발사](barber.md)** (Barber): 음악 박자에 맞춰 가장 가까운 사람 쪽으로 점프 이동
- **[집사](butler.md)** (Butler): 평소엔 공격 안 함. 혼자 남은 사람을 노림. 맞으면 광폭. 죽으면 위장 말벌·부엌칼 (Kitchen knife)
- **[코일헤드](coil-head.md)** (Coil-Head): 보고 있으면 멈춤. 안 보면 빠르게 다가옴
- **[포자 도마뱀](spore-lizard.md)** (Spore Lizard): 보이면 도망. 몰리거나 맞으면 반격
- **[하이그로디어](hygrodere.md)** (Hygrodere): 시야 감지 없음. 가장 가까운 사람 쪽으로 천천히 이동. 붐박스를 들으면 얌전해짐
- **[호두까기 인형](nutcracker.md)** (Nutcracker): 머리를 돌려 감시, 감시 중 움직이면 사격

### 외부 {#행동-외부}

- **[개코 매](baboon-hawk.md)** (Baboon Hawk): 무리 지어 다니며 폐기물을 둥지로 가져감. 위협도에 따라 위협·공격
- **[눈 없는 개](eyeless-dog.md)** (Eyeless Dog): 소리만 들음. 걷기 7.2m·달리기 10.8m 안이면 바로 분노
- **[숲지기](forest-keeper.md)** (Forest Keeper): 시야 50°/70m. 보이는 동안 게이지가 차면 추격
- **[올드 버드](old-bird.md)** (Old Bird): 시야 안 대상을 추적, 화염·미사일. 코어를 뽑으면 둥지마다 깨어남
- **[육지 레비아탄](earth-leviathan.md)** (Earth Leviathan): 땅속에서 15m 안 플레이어를 노려 솟아오름
- **[페이오파](feiopar.md)** (Feiopar): 나무 위에서 노리다 덮침

### 주간 {#행동-주간}

- **[거대 딱따구리](giant-sapsucker.md)** (Giant Sapsucker): 알 둥지를 지킴. 알을 가져가면 추격, 문을 부숨
- **[만티코일](manticoil.md)** (Manticoil): 들판을 날아다님. 공격 안 함
- **[배회 메뚜기](roaming-locust.md)** (Roaming Locust): 떼 지어 떠다님. 다가가면 흩어짐
- **[튤립 뱀](tulip-snake.md)** (Tulip Snake): 머리에 달라붙어 플레이어를 들어 올림
- **[회로 벌](circuit-bees.md)** (Circuit Bees): 벌집 (Hive) 주변을 지킴. 벌집을 들면 그 사람을 끝까지 추격

### 은폐 수풀 {#행동-은폐-수풀}

- **[납치범 여우](kidnapper-fox.md)** (Kidnapper Fox): 은폐 수풀에 숨어 있다가 가까이 온 플레이어를 혀로 끌고 감

### 특수 {#행동-특수}

- **[시체꽃](cadaver-bloom.md)** (Cadaver Bloom): 시체 증식종 감염자가 터지거나 감염 35% 넘게 죽으면 생김
- **[위장 말벌](mask-hornets.md)** (Mask Hornets): 집사가 죽으면 나와서 추격

## 등장 확률

그 위성에서 **하루 동안 한 마리 이상 나올 확률**입니다. 색이 진할수록 높고, 빈칸은 안 나옵니다.

- 실내·외부는 일식 (Eclipsed) 아님, 마감 첫날(D-3) 기준입니다. 마감이 가깝거나 일식이면 더 높습니다.
- 몬스터를 죽이지 않았다고 보고 계산했습니다. ([시간대별 기대 스폰](../moons/forecast.md#계산-방법))
- 희귀도와 시각별 뽑힐 확률은 각 몬스터 문서와 [위성](../moons/index.md) 문서에 있습니다.

### 실내 {#등장-실내}

| 몬스터 | 익스 | 어슈 | 보우 | 오펜 | 마치 | 애더 | 렌드 | 다인 | 타이 | 아터 | 엠브 |
|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| 가면 쓴 사람 (Masked) |  |  |  |  |  | <span class="lc-heat" style="--p:0.18">3%</span> | <span class="lc-heat" style="--p:0.62">39%</span> |  | <span class="lc-heat" style="--p:0.74">55%</span> | <span class="lc-heat" style="--p:0.68">47%</span> |  |
| 광대 (Jester) |  |  |  |  | <span class="lc-heat" style="--p:0.00">1% 미만</span> | <span class="lc-heat" style="--p:0.00">1% 미만</span> | <span class="lc-heat" style="--p:0.78">61%</span> | <span class="lc-heat" style="--p:0.52">27%</span> | <span class="lc-heat" style="--p:0.88">78%</span> | <span class="lc-heat" style="--p:0.65">42%</span> |  |
| 늪지 점액괴어 (Backwater Gunkfish) | <span class="lc-heat" style="--p:0.18">3%</span> | <span class="lc-heat" style="--p:0.36">13%</span> | <span class="lc-heat" style="--p:0.51">26%</span> | <span class="lc-heat" style="--p:0.68">46%</span> | <span class="lc-heat" style="--p:0.93">86%</span> | <span class="lc-heat" style="--p:0.61">38%</span> | <span class="lc-heat" style="--p:0.36">13%</span> | <span class="lc-heat" style="--p:0.30">9%</span> | <span class="lc-heat" style="--p:0.87">76%</span> | <span class="lc-heat" style="--p:0.53">28%</span> |  |
| 벙커 거미 (Bunker Spider) | <span class="lc-heat" style="--p:0.73">54%</span> | <span class="lc-heat" style="--p:0.78">60%</span> | <span class="lc-heat" style="--p:0.65">42%</span> | <span class="lc-heat" style="--p:0.89">80%</span> | <span class="lc-heat" style="--p:0.91">84%</span> | <span class="lc-heat" style="--p:0.90">81%</span> | <span class="lc-heat" style="--p:0.72">52%</span> | <span class="lc-heat" style="--p:0.49">24%</span> | <span class="lc-heat" style="--p:0.86">75%</span> | <span class="lc-heat" style="--p:0.70">48%</span> | <span class="lc-heat" style="--p:0.63">39%</span> |
| 브래컨 (Bracken) | <span class="lc-heat" style="--p:0.25">6%</span> | <span class="lc-heat" style="--p:0.28">8%</span> | <span class="lc-heat" style="--p:0.76">58%</span> | <span class="lc-heat" style="--p:0.24">6%</span> | <span class="lc-heat" style="--p:0.82">67%</span> | <span class="lc-heat" style="--p:0.75">56%</span> | <span class="lc-heat" style="--p:0.70">49%</span> | <span class="lc-heat" style="--p:0.60">37%</span> | <span class="lc-heat" style="--p:0.81">66%</span> | <span class="lc-heat" style="--p:0.66">44%</span> | <span class="lc-heat" style="--p:0.17">3%</span> |
| 비축 벌레 (Hoarding Bug) | <span class="lc-heat" style="--p:0.63">39%</span> | <span class="lc-heat" style="--p:0.86">73%</span> | <span class="lc-heat" style="--p:0.82">67%</span> | <span class="lc-heat" style="--p:0.69">48%</span> | <span class="lc-heat" style="--p:0.84">70%</span> | <span class="lc-heat" style="--p:0.86">74%</span> |  | <span class="lc-heat" style="--p:0.68">46%</span> | <span class="lc-heat" style="--p:0.79">63%</span> | <span class="lc-heat" style="--p:0.71">51%</span> | <span class="lc-heat" style="--p:0.95">91%</span> |
| 시체 증식종 (Cadaver Growths) |  |  |  |  |  | <span class="lc-heat" style="--p:1.00">100%</span> | <span class="lc-heat" style="--p:0.28">8%</span> | <span class="lc-heat" style="--p:0.73">54%</span> |  | <span class="lc-heat" style="--p:0.41">17%</span> |  |
| 맨이터 (Maneater) |  | <span class="lc-heat" style="--p:0.41">17%</span> | <span class="lc-heat" style="--p:0.72">52%</span> | <span class="lc-heat" style="--p:0.48">23%</span> | <span class="lc-heat" style="--p:0.49">24%</span> | <span class="lc-heat" style="--p:0.35">12%</span> |  | <span class="lc-heat" style="--p:0.36">13%</span> |  | <span class="lc-heat" style="--p:0.29">9%</span> |  |
| 썸퍼 (Thumper) | <span class="lc-heat" style="--p:0.34">12%</span> | <span class="lc-heat" style="--p:0.47">22%</span> | <span class="lc-heat" style="--p:0.28">8%</span> | <span class="lc-heat" style="--p:0.96">93%</span> | <span class="lc-heat" style="--p:0.96">92%</span> | <span class="lc-heat" style="--p:0.72">51%</span> |  | <span class="lc-heat" style="--p:0.38">14%</span> | <span class="lc-heat" style="--p:0.86">74%</span> | <span class="lc-heat" style="--p:0.67">45%</span> | <span class="lc-heat" style="--p:0.68">46%</span> |
| 올가미 벼룩 (Snare Flea) | <span class="lc-heat" style="--p:0.79">63%</span> | <span class="lc-heat" style="--p:0.89">80%</span> | <span class="lc-heat" style="--p:0.76">58%</span> | <span class="lc-heat" style="--p:0.84">70%</span> | <span class="lc-heat" style="--p:0.85">72%</span> | <span class="lc-heat" style="--p:0.87">75%</span> | <span class="lc-heat" style="--p:0.68">47%</span> | <span class="lc-heat" style="--p:0.68">46%</span> | <span class="lc-heat" style="--p:0.87">76%</span> | <span class="lc-heat" style="--p:0.66">43%</span> | <span class="lc-heat" style="--p:0.55">30%</span> |
| 유령 소녀 (Ghost Girl) | <span class="lc-heat" style="--p:0.10">1%</span> | <span class="lc-heat" style="--p:0.09">1%</span> |  |  |  | <span class="lc-heat" style="--p:0.16">3%</span> | <span class="lc-heat" style="--p:0.54">29%</span> | <span class="lc-heat" style="--p:0.42">18%</span> | <span class="lc-heat" style="--p:0.57">32%</span> | <span class="lc-heat" style="--p:0.46">21%</span> |  |
| 이발사 (Barber) |  | <span class="lc-heat" style="--p:0.11">1%</span> | <span class="lc-heat" style="--p:0.23">5%</span> |  |  | <span class="lc-heat" style="--p:0.09">1%</span> | <span class="lc-heat" style="--p:0.23">5%</span> | <span class="lc-heat" style="--p:0.44">20%</span> |  | <span class="lc-heat" style="--p:0.21">4%</span> | <span class="lc-heat" style="--p:0.52">27%</span> |
| 집사 (Butler) |  |  |  |  |  |  | <span class="lc-heat" style="--p:0.48">24%</span> | <span class="lc-heat" style="--p:0.86">74%</span> |  | <span class="lc-heat" style="--p:0.67">45%</span> |  |
| 코일헤드 (Coil-Head) |  |  | <span class="lc-heat" style="--p:0.32">10%</span> | <span class="lc-heat" style="--p:0.82">67%</span> | <span class="lc-heat" style="--p:0.53">29%</span> | <span class="lc-heat" style="--p:0.65">42%</span> | <span class="lc-heat" style="--p:0.77">59%</span> | <span class="lc-heat" style="--p:0.59">35%</span> | <span class="lc-heat" style="--p:0.89">79%</span> | <span class="lc-heat" style="--p:0.68">47%</span> | <span class="lc-heat" style="--p:0.68">46%</span> |
| 포자 도마뱀 (Spore Lizard) | <span class="lc-heat" style="--p:0.62">39%</span> | <span class="lc-heat" style="--p:0.45">21%</span> | <span class="lc-heat" style="--p:0.54">29%</span> | <span class="lc-heat" style="--p:0.49">24%</span> | <span class="lc-heat" style="--p:0.51">26%</span> | <span class="lc-heat" style="--p:0.82">66%</span> | <span class="lc-heat" style="--p:0.35">13%</span> | <span class="lc-heat" style="--p:0.48">23%</span> | <span class="lc-heat" style="--p:0.58">34%</span> | <span class="lc-heat" style="--p:0.70">49%</span> | <span class="lc-heat" style="--p:0.77">59%</span> |
| 하이그로디어 (Hygrodere) | <span class="lc-heat" style="--p:0.64">42%</span> | <span class="lc-heat" style="--p:0.60">36%</span> | <span class="lc-heat" style="--p:0.62">38%</span> | <span class="lc-heat" style="--p:0.87">76%</span> | <span class="lc-heat" style="--p:0.63">39%</span> | <span class="lc-heat" style="--p:0.82">68%</span> | <span class="lc-heat" style="--p:0.33">11%</span> | <span class="lc-heat" style="--p:0.67">45%</span> | <span class="lc-heat" style="--p:0.62">39%</span> | <span class="lc-heat" style="--p:0.63">40%</span> | <span class="lc-heat" style="--p:0.81">65%</span> |
| 호두까기 인형 (Nutcracker) | <span class="lc-heat" style="--p:0.13">2%</span> | <span class="lc-heat" style="--p:0.12">1%</span> |  | <span class="lc-heat" style="--p:0.29">8%</span> | <span class="lc-heat" style="--p:0.32">10%</span> | <span class="lc-heat" style="--p:0.24">6%</span> | <span class="lc-heat" style="--p:0.94">88%</span> | <span class="lc-heat" style="--p:0.63">40%</span> | <span class="lc-heat" style="--p:0.92">85%</span> | <span class="lc-heat" style="--p:0.72">52%</span> | <span class="lc-heat" style="--p:0.65">42%</span> |

### 외부 {#등장-외부}

| 몬스터 | 익스 | 어슈 | 보우 | 오펜 | 마치 | 애더 | 렌드 | 다인 | 타이 | 아터 | 엠브 |
|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| 개코 매 (Baboon Hawk) |  | <span class="lc-heat" style="--p:0.56">32%</span> | <span class="lc-heat" style="--p:0.75">56%</span> | <span class="lc-heat" style="--p:0.83">70%</span> | <span class="lc-heat" style="--p:0.82">67%</span> | <span class="lc-heat" style="--p:0.95">90%</span> |  |  |  | <span class="lc-heat" style="--p:0.79">63%</span> |  |
| 눈 없는 개 (Eyeless Dog) | <span class="lc-heat" style="--p:0.79">62%</span> | <span class="lc-heat" style="--p:0.89">80%</span> | <span class="lc-heat" style="--p:0.18">3%</span> | <span class="lc-heat" style="--p:0.93">86%</span> | <span class="lc-heat" style="--p:0.86">74%</span> | <span class="lc-heat" style="--p:0.77">60%</span> | <span class="lc-heat" style="--p:0.85">73%</span> | <span class="lc-heat" style="--p:0.61">38%</span> | <span class="lc-heat" style="--p:0.94">89%</span> | <span class="lc-heat" style="--p:0.84">70%</span> | <span class="lc-heat" style="--p:0.65">43%</span> |
| 숲지기 (Forest Keeper) | <span class="lc-heat" style="--p:0.10">1%</span> | <span class="lc-heat" style="--p:0.11">1%</span> | <span class="lc-heat" style="--p:0.83">70%</span> | <span class="lc-heat" style="--p:0.37">14%</span> | <span class="lc-heat" style="--p:0.91">84%</span> | <span class="lc-heat" style="--p:0.70">48%</span> | <span class="lc-heat" style="--p:0.79">63%</span> | <span class="lc-heat" style="--p:1.00">100%</span> | <span class="lc-heat" style="--p:0.75">57%</span> | <span class="lc-heat" style="--p:0.87">76%</span> | <span class="lc-heat" style="--p:0.64">42%</span> |
| 올드 버드 (Old Bird) | <span class="lc-heat" style="--p:0.20">4%</span> |  | <span class="lc-heat" style="--p:0.04">1% 미만</span> | <span class="lc-heat" style="--p:0.26">7%</span> |  | <span class="lc-heat" style="--p:0.34">12%</span> |  | <span class="lc-heat" style="--p:0.25">6%</span> | <span class="lc-heat" style="--p:0.34">12%</span> | <span class="lc-heat" style="--p:0.96">92%</span> | <span class="lc-heat" style="--p:1.00">100%</span> |
| 육지 레비아탄 (Earth Leviathan) | <span class="lc-heat" style="--p:0.72">52%</span> | <span class="lc-heat" style="--p:0.92">84%</span> | <span class="lc-heat" style="--p:0.26">7%</span> | <span class="lc-heat" style="--p:0.70">50%</span> | <span class="lc-heat" style="--p:0.47">22%</span> | <span class="lc-heat" style="--p:0.50">25%</span> |  | <span class="lc-heat" style="--p:0.47">22%</span> | <span class="lc-heat" style="--p:0.31">10%</span> | <span class="lc-heat" style="--p:0.57">33%</span> | <span class="lc-heat" style="--p:0.90">81%</span> |
| 페이오파 (Feiopar) |  |  | <span class="lc-heat" style="--p:0.86">74%</span> |  | <span class="lc-heat" style="--p:0.72">51%</span> |  |  |  |  |  |  |

### 주간 {#등장-주간}

| 몬스터 | 익스 | 어슈 | 보우 | 오펜 | 마치 | 애더 | 렌드 | 다인 | 타이 | 아터 | 엠브 |
|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| 거대 딱따구리 (Giant Sapsucker) |  | <span class="lc-heat" style="--p:0.38">15%</span> | <span class="lc-heat" style="--p:0.48">23%</span> |  |  | <span class="lc-heat" style="--p:0.38">15%</span> |  |  |  |  |  |
| 만티코일 (Manticoil) | <span class="lc-heat" style="--p:0.90">81%</span> | <span class="lc-heat" style="--p:0.99">99%</span> | <span class="lc-heat" style="--p:0.98">95%</span> | <span class="lc-heat" style="--p:0.39">15%</span> | <span class="lc-heat" style="--p:0.98">97%</span> | <span class="lc-heat" style="--p:0.99">97%</span> |  |  |  | <span class="lc-heat" style="--p:0.91">82%</span> |  |
| 배회 메뚜기 (Roaming Locust) | <span class="lc-heat" style="--p:0.85">73%</span> | <span class="lc-heat" style="--p:0.83">68%</span> | <span class="lc-heat" style="--p:0.96">92%</span> |  | <span class="lc-heat" style="--p:0.96">93%</span> | <span class="lc-heat" style="--p:1.00">99%</span> |  |  |  | <span class="lc-heat" style="--p:0.84">71%</span> |  |
| 튤립 뱀 (Tulip Snake) |  | <span class="lc-heat" style="--p:0.19">4%</span> | <span class="lc-heat" style="--p:0.55">30%</span> |  | <span class="lc-heat" style="--p:0.00">1% 미만</span> | <span class="lc-heat" style="--p:0.88">78%</span> |  |  |  | <span class="lc-heat" style="--p:0.30">9%</span> |  |
| 회로 벌 (Circuit Bees) | <span class="lc-heat" style="--p:0.47">22%</span> | <span class="lc-heat" style="--p:0.90">81%</span> | <span class="lc-heat" style="--p:0.66">43%</span> |  | <span class="lc-heat" style="--p:0.80">65%</span> | <span class="lc-heat" style="--p:0.63">40%</span> |  |  |  | <span class="lc-heat" style="--p:0.45">20%</span> |  |

### 은폐 수풀 {#등장-은폐-수풀}

납치범 여우는 희귀도 표가 아니라 은폐 수풀에서 나옵니다. 수풀은 마치와 회사를 뺀 모든 위성에 생길 수 있습니다. ([은폐 수풀](../environment/vain-shroud.md#단계-위성별))

## 시간대

몬스터마다 시간 곡선(`EnemyType.probabilityCurve`)이 있습니다.
그 시각의 희귀도에 이 값을 곱합니다. (1 = 그대로, 0 = 안 나옴)

- 시각은 [곡선을 평가하는 시각](../moons/spawning.md#스폰-배치-시각)입니다.
- 이 곡선 말고는 **시각 조건이 없습니다.**
    - "야간 몬스터"라도 위성의 외부 스폰 곡선이 낮에 0보다 크면 낮에도 나옵니다.
- **주간** 몬스터는 "떠남" 시각이 지나면 떠나고, 그 뒤로는 스폰되지도 않습니다.

### 실내 {#시간-실내}

| 몬스터 | 06시 | 08시 | 10시 | 12시 | 14시 | 16시 | 18시 | 20시 | 22시 |
|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| 가면 쓴 사람 (Masked) | 0.96 | 0.97 | 0.98 | 0.99 | 0.99 | 0.99 | 0.99 | 0.99 | 0.99 |
| 광대 (Jester) | 0.81 | 0.86 | 0.90 | 0.93 | 0.95 | 0.96 | 0.96 | 0.97 | 0.98 |
| 늪지 점액괴어 (Backwater Gunkfish) | 1.00 | 1.00 | 1.00 | 1.00 | 0.99 | 0.97 | 0.95 | 0.90 | 0.82 |
| 벙커 거미 (Bunker Spider) | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |
| 브래컨 (Bracken) | 0.47 | 0.48 | 0.55 | 0.68 | 0.84 | 0.94 | 0.95 | 0.96 | 0.98 |
| 비축 벌레 (Hoarding Bug) | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |
| 시체 증식종 (Cadaver Growths) | 1.00 | 1.00 | 1.00 | 0.99 | 0.97 | 0.93 | 0.87 | 0.77 | 0.57 |
| 맨이터 (Maneater) | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |
| 썸퍼 (Thumper) | 0.97 | 0.98 | 0.99 | 0.99 | 0.99 | 1.00 | 1.00 | 1.00 | 1.00 |
| 올가미 벼룩 (Snare Flea) | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |
| 유령 소녀 (Ghost Girl) | 0.98 | 0.99 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |
| 이발사 (Barber) | 1.00 | 0.79 | 0.61 | 0.45 | 0.32 | 0.21 | 0.12 | 0.06 | 0.02 |
| 집사 (Butler) | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |
| 코일헤드 (Coil-Head) | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |
| 포자 도마뱀 (Spore Lizard) | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |
| 하이그로디어 (Hygrodere) | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 0.99 | 0.97 |
| 호두까기 인형 (Nutcracker) | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |

### 외부 {#시간-외부}

| 몬스터 | 06시 | 08시 | 10시 | 12시 | 14시 | 16시 | 18시 | 20시 | 22시 |
|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| 개코 매 (Baboon Hawk) | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |
| 눈 없는 개 (Eyeless Dog) | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |
| 숲지기 (Forest Keeper) | 0.49 | 0.73 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |
| 올드 버드 (Old Bird) | 0.24 | 0.28 | 0.37 | 0.50 | 0.64 | 0.79 | 0.94 | 1.06 | 1.15 |
| 육지 레비아탄 (Earth Leviathan) | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |
| 페이오파 (Feiopar) | 1.15 | 1.13 | 1.12 | 1.10 | 1.08 | 1.07 | 1.05 | 1.03 | 0.96 |

### 주간 {#시간-주간}

| 몬스터 | 06시 | 08시 | 10시 | 12시 | 14시 | 16시 | 18시 | 20시 | 22시 | 떠남 |
|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|---|
| 거대 딱따구리 (Giant Sapsucker) | 1.00 | 0.96 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 23:57 |
| 만티코일 (Manticoil) | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 0.93 | 0.84 | 0.69 | 0.44 | 11:58 |
| 배회 메뚜기 (Roaming Locust) | 0.53 | 0.65 | 0.78 | 0.90 | 0.98 | 1.00 | 0.84 | 0.54 | 0.22 | 19:41 |
| 튤립 뱀 (Tulip Snake) | 0.49 | 0.65 | 0.80 | 0.87 | 0.92 | 0.95 | 0.97 | 0.99 | 1.00 | 15:21 |
| 회로 벌 (Circuit Bees) | 1.00 | 0.96 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 23:57 |

### 은폐 수풀 {#시간-은폐-수풀}

| 몬스터 | 06시 | 08시 | 10시 | 12시 | 14시 | 16시 | 18시 | 20시 | 22시 |
|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| 납치범 여우 (Kidnapper Fox) | 1.00 | 1.00 | 1.00 | 0.99 | 0.95 | 0.88 | 0.76 | 0.58 | 0.33 |

## 기절

- `stunTimeMultiplier`가 클수록 오래 기절합니다. 계산은 [기절](combat.md#기절), 몬스터별 시간은 [섬광탄](../items/stun-grenade.md#몬스터별-기절-시간)에 있습니다.
- 섬광탄·잽건이 **안 통하는** 몬스터
    - 배회 메뚜기, 튤립 뱀, 회로 벌
    - 유령 소녀, 육지 레비아탄, 시체 증식종
