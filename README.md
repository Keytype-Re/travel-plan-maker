<p align="center">
  <img src="assets/banner.svg" alt="travel-plan-maker: 여행 중에 휴대폰으로 바로 쓰는 여행 계획" width="100%">
</p>

<h1 align="center">✈️ travel-plan-maker</h1>

<p align="center">
  취향을 묻고, 예약부터 잡고, 일정·식당·교통·예산을 <b>노션 페이지</b>로 정리해 주는 해외여행 계획 스킬
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Agent_Skill-SKILL.md-1f7a8c" alt="Agent Skill">
  <img src="https://img.shields.io/badge/언어-한국어-12355b" alt="언어: 한국어">
  <img src="https://img.shields.io/badge/출력-Notion_·_Markdown-ef476f" alt="출력: Notion, Markdown">
</p>

<p align="center">
  <a href="#빠른-시작">빠른 시작</a> ·
  <a href="#특징">특징</a> ·
  <a href="#진행-단계">진행 단계</a> ·
  <a href="#설치">설치</a> ·
  <a href="#구글-my-maps-지도-만들기">지도 만들기</a>
</p>

---

여행 중에는 긴 계획을 읽을 시간이 없습니다. 이 스킬은 자료가 많은 계획보다 **현장에서 바로 쓰기 편한 계획**을 만듭니다. 실제 여행을 계획하고 돌아본 경험을 바탕으로 만들었습니다.

## 빠른 시작

```bash
npx skills add Keytype-Re/travel-plan-maker
```

설치한 뒤 평소처럼 말하면 됩니다.

```text
도쿄 4박 5일 일정 짜줘
```

터미널을 쓰지 않는다면 [Claude 앱에 설치하는 방법](#claude-앱)을 보세요.

## 특징

여행지를 추천하는 것보다 **계획을 실제로 쓰고, 고치고, 다음 여행으로 잇는 것**에 집중합니다.

### 📱 현장에서 보기 편한 일정표

- 메인에는 날짜별 일정만 두고, 자세한 내용은 세부 페이지로 나눕니다.
- 이동 페이지는 공항, 도시 간 열차, 복잡한 환승, 막차가 걸린 구간에만 만듭니다. 짧은 이동은 일정 한 줄로 끝냅니다.
- 비행기나 열차처럼 고정된 교통만 분 단위로 적고, 나머지 시간은 넉넉하게 잡습니다.
- 예산은 현지 통화로 정리하고 합계를 맨 위에 둡니다. "돈을 더 써도 되나"를 바로 판단할 수 있습니다.
- 현금만 받는 곳에는 💴를 붙이고, 준비할 현금을 따로 계산합니다.

### 📌 예약을 기준으로 짜는 일정

꼭 가고 싶은 식당과 시간 지정 입장을 먼저 정합니다. 예약 방법과 예약이 열리는 시점을 조사하고, 확정된 예약 시간에 맞춰 나머지 일정을 배치합니다. 일정을 다 짠 뒤 예약이 안 돼서 처음부터 다시 짜는 일을 줄여 줍니다.

### 🔄 하나가 바뀌면 관련된 곳을 함께 수정

저녁 식당 하나만 바뀌어도 고칠 곳은 여러 군데입니다. [변경 체크리스트](skills/travel-plan-maker/references/change-checklist.md)로 빠뜨리는 곳을 줄입니다.

```mermaid
flowchart LR
  A["🍞 저녁 식당 변경"] --> B["일정·예약 목록"]
  A --> C["식당 상세 정보"]
  A --> D["앞뒤 이동 시간"]
  A --> E["식비·현금·교통비"]
  A --> F["지도 경로"]
  B & C & D & E & F --> G["✅ 메인 일정 다시 확인"]
```

### 🇯🇵 일본 여행에 맞춘 조사 기준

| 항목 | 기준 |
|---|---|
| 식당 | 타베로그 3.20 이상이 기본, 3.50 이상은 예약·대기 고려 |
| 새로 연 가게 | 다른 사이트 평점이 높으면 예외로 포함 |
| 결제 | 현금만 받는지, PayPay가 되는지 확인 |
| 추가 요금 | 오토시(자릿세)와 서비스료를 1인 예산에 포함 |
| 교통 | IC카드, 컨택리스 승차, 하루 상한 비교 |

식당 기준은 취향에 맞게 바꿀 수 있습니다. 다른 나라는 구글 평점 4.0 이상, 리뷰 100개 이상이 기본입니다.

### 🧳 다녀올수록 나에게 맞는 계획

취향, 체력, 식성, 결제 카드를 `trip-profile.md`에 저장해 다음에는 바뀐 점만 묻습니다. 여행 후에는 자주 본 페이지, 실제 지출, 빡빡했던 날을 돌아보고 다음 계획에 반영합니다.

### 🔍 모르는 것은 지어내지 않기

영업시간과 요금은 출처를 남기고, 확인하지 못한 정보는 "확인 필요"로 표시합니다.

## 진행 단계

한 번에 끝까지 만들지 않습니다. ✋ 단계에서는 멈추고 확인을 받습니다.

| 단계 | 하는 일 | 확인 |
|---|---|:---:|
| 0 | 여행자 정보와 취향 묻기 | ✋ |
| 1 | 꼭 예약할 곳 정하기 | ✋ |
| 2 | 날짜별 뼈대 짜기 | ✋ |
| 3 | 식당·장소·교통 조사 | |
| 4 | 계획 작성 | ✋ |
| 5 | 예산과 교통비 계산 | ✋ |
| 6 | 지도·준비물·할 일 정리 | |
| 7 | 출발 직전 변경 반영 | |
| 8 | 여행 후 회고 | |

## 이렇게 말해 보세요

| 상황 | 예시 |
|---|---|
| 처음 계획할 때 | `여행 일정 노션으로 만들어줘` |
| 식당을 찾을 때 | `맛집 찾아서 일정에 넣어줘` |
| 돈이 궁금할 때 | `여행 예산 계산해줘` |
| 예약이 바뀌었을 때 | `예약 바뀌었어 반영해줘` |
| 다녀온 뒤 | `여행 다녀왔어 정리해줘` |

## 설치

### Claude 앱

1. [`travel-plan-maker.skill`](dist/travel-plan-maker.skill)을 내려받습니다.
2. [Claude에서 스킬 사용하기](https://support.claude.com/en/articles/12512180-using-skills-in-claude) 안내에 따라 업로드합니다.

### Claude Code

`npx` 대신 직접 복사해도 됩니다.

```bash
git clone https://github.com/Keytype-Re/travel-plan-maker.git
mkdir -p ~/.claude/skills
cp -r travel-plan-maker/skills/travel-plan-maker ~/.claude/skills/
```

### 함께 쓰면 좋은 도구

모두 선택 사항입니다.

| 도구 | 있으면 | 없으면 |
|---|---|---|
| 노션 연결 | 노션 페이지로 작성 | 마크다운 파일로 작성 |
| 웹 검색 | 영업시간·요금을 출처와 함께 조사 | "확인 필요"로 표시 |
| Python 3.9+ | My Maps용 KML 생성 | 지도 링크만 제공 |

## 구글 My Maps 지도 만들기

장소를 CSV로 적으면 날짜별 레이어 KML과 전체 합본을 만듭니다. 추가 패키지는 필요 없습니다. 보통은 스킬이 알아서 실행하지만 직접 쓸 수도 있습니다.

```csv
layer,layer_name,color,route,name,lat,lng,query,notes
d1,3/18(수) 도착,E53935,1,① 오사카역,34.7025,135.4959,大阪駅,🚉 도착
d1,3/18(수) 도착,E53935,1,② 도톤보리,34.6687,135.5013,道頓堀,🌆 야경 | 도보 이동
```

```bash
python skills/travel-plan-maker/scripts/build_kml.py places.csv output --title "오사카 여행"
```

만들어진 KML 파일을 구글 My Maps에서 가져오면 됩니다. 지도의 선은 이동 순서를 보여주는 직선이며 실제 경로가 아닙니다.

## 폴더 구조

```text
travel-plan-maker/
├─ dist/travel-plan-maker.skill     # Claude 앱 업로드용
└─ skills/travel-plan-maker/
   ├─ SKILL.md                      # 원칙과 진행 단계
   ├─ references/
   │  ├─ output-format.md           # 노션·마크다운 형식
   │  ├─ research-rules.md          # 식당·교통 조사 기준
   │  ├─ budget.md                  # 예산 계산 규칙
   │  ├─ change-checklist.md        # 변경할 때 같이 고칠 곳
   │  ├─ retrospective.md           # 여행 후 회고 질문
   │  ├─ trip-profile-template.md   # 여행자 프로필 형식
   │  └─ countries/japan.md         # 일본 여행 팁
   └─ scripts/build_kml.py          # My Maps용 KML 생성
```

## 알아두세요

- 나라별 참고 파일은 지금 **일본**만 있습니다. 다른 나라는 같은 항목을 검색해서 채웁니다.
- 예약은 직접 해야 합니다. 스킬은 예약 방법과 추천 시간을 알려줍니다.
- 영업시간·요금·입국 규정은 바뀔 수 있으니 출발 전에 공식 안내를 확인하세요.
- `trip-profile.md`에는 개인 취향과 여행 정보가 담깁니다. 공개 저장소에 올리지 마세요.

## 기여하기

새 나라의 여행 팁을 환영합니다. [`japan.md`](skills/travel-plan-maker/references/countries/japan.md)처럼 평점 사이트, 교통카드, 결제 문화, 예약 플랫폼, 입국 서류를 정리해 `references/countries/`에 추가하고 PR을 보내 주세요.
