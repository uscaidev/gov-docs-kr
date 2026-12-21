<p align="center">
  <img src="assets/banner.svg" alt="gov-docs-kr — 한국 공공기관 문서 작성 AI 스킬" width="100%">
</p>

<p align="center">
  <a href="https://github.com/uscaidev/gov-docs-kr/stargazers"><img src="https://img.shields.io/github/stars/uscaidev/gov-docs-kr?style=for-the-badge&logo=github&color=f5c518" alt="GitHub Stars"></a>
  <img src="https://img.shields.io/badge/version-1.0.1-blue?style=for-the-badge" alt="Version">
  <img src="https://img.shields.io/badge/lang-한국어-0d3b66?style=for-the-badge" alt="Korean">
  <img src="https://img.shields.io/badge/platform-Claude%20Code-d97706?style=for-the-badge" alt="Claude Code">
</p>

# gov-docs-kr

> **공문서는 작성자의 기분대로 만드는 작품이 아니라, 보고받는 사람에게 보기 쉽게 맞추는 커스터마이즈 제품이다.**

한국 공공기관(중앙부처·지자체·공공기관) 실무 문서를 AI가 실무자의 눈높이로 작성·다듬어 주는 AI 스킬입니다. 결과물을 통째로 갈아엎지 않고, **"원문 → 수정안 — 이렇게 바꾸면 어떨까요?"** 형식으로 제안하며, 선택 기준을 제공합니다.

---

## 📌 왜 만들었나

AI에게 공문서를 맡기면 두 가지 문제가 생깁니다.

1. **공무원 문서처럼 생기지 않는다** — 개조식·직독직해·꾸러미 구조 같은 실무 관행을 모른다.
2. **AI 티가 난다** — 번역투("~를 통해"), 기계적 병렬("첫째/둘째/셋째"), AI 관용구("결론적으로")가 배어 나온다.

gov-docs-kr은 공공기관 실무 문서 작성 노하우를 AI가 소비할 수 있는 절차·체크리스트·예제로 정리하고, 마지막에 **AI 티 제거 윤문 단계**까지 거쳐 사람이 쓴 공문서에 가까운 결과를 냅니다.

## ✨ 무엇을 해주나

| 기능 | 설명 | 배포 |
|---|---|---|
| **보고서 초안** | 현황·계획·방침 보고 판별 → 꾸러미(계층) 구조, 개조식 출력, 방침보고 실무 의견 규칙 | ⭐ 상시  |
| **보도자료 초안** | 역피라미드 구조(제목·부제·리드·본문·인용·붙임), 제목 패턴 4종, 리드문·인용 멘트 | ⭐ 상시 |
| **검토·퇴고** | 보고서·보도자료 구조 검토 + 문장 검토 2단 — 지적마다 원문 → 수정안 제안 | ⭐ 상시 |
| **문장 다듬기** | 애매어 제거, 주술 호응, 박자(병렬), '등' 규칙, 대체 표현 사전 | ⭐ 상시 |
| **AI 티 제거 윤문** | 번역투·기계적 병렬·AI 관용구·균일 리듬 제거. 개조식 등 공문서 관행은 보호 | ⭐ 상시 |
| **의전 소개 순서** | 참석자 명단 → 소개 순서 판정(정부조직법 서열 + 예외 규칙) + 근거 제시 | ⭐ 상시 |
| **보고 요령 자문** | 보고 타이밍·보고라인·의견 내기 상담 | ⭐ 상시 |
| **말씀자료 초안 (6유형)** | 현장 말씀·영상 메시지·언론브리핑·담화문·서면축사·발간사 — 유형별 구조·실례·견본, 축사·기념사·인사말 포함 | 📮 **개별 배포** |

## 🧭 배포 정책

거의 모든 기능을 무상으로 배포합니다. 단 하나의 예외가 **말씀자료 초안**입니다.

- ⭐ **상시·수시 배포 (이 저장소)**: 위 표의 무상 기능 전부. **사용 전 이 저장소에 Star(⭐)를 눌러 주세요** — 상시 배포판의 이용 조건이자, 유지·개선의 동력입니다.
- 📮 **개별 배포 — 말씀자료 초안**: 참조 분량이 스킬 전체의 40%에 달하고 유형 각론·견본 전문까지 로드해 가장 많은 토큰을 쓰는 기능이라, **의성군청으로 연락 주시면 개별 제공**합니다.
  - 신청: [말씀자료 모듈 신청 이슈 열기](../../issues/new?template=full-edition-request.md) 또는 의성군청 **AI 데이터팀 datahj@kroea.kr**
  - 신청 시 GitHub 계정의 Star 여부를 확인합니다 — 꼭 눌러주세용~~ ㅎㅎ ⭐

## 🚀 설치 (상시 배포판)

**1. 먼저 ⭐ Star를 눌러 주세요** (우측 상단)

**2. Claude Code 플러그인 마켓플레이스**

```
/plugin marketplace add uscaidev/gov-docs-kr
/plugin install gov-docs-core@gov-docs-kr
```

**2-1. (선택) AI 티 윤문 전문 스킬 함께 설치**

```
/plugin install humanize-korean@gov-docs-kr
```

`humanize-korean`은 epoko77-ai 님이 만들고 있는 [im-not-ai](https://github.com/epoko77-ai/im-not-ai)(MIT 라이선스)입니다. 이 저장소에 복사본을 두지 않고 원저장소를 직접 가리키므로, 설치하거나 `/plugin marketplace update gov-docs-kr`로 갱신할 때 원작자의 최신판을 받아옵니다. 문서 전체를 깊게 윤문할 때 쓰고, 초안 마무리 단계의 가벼운 윤문은 `gov-docs-core`가 자체 규칙(`style-polish.md`)으로 처리합니다.

**3. 또는 로컬 설치**

```bash
git clone https://github.com/uscaidev/gov-docs-kr.git
```

클론 후 `plugins/gov-docs-core/skills/gov-docs-core/`를 Claude Code 스킬 경로에 복사합니다.

## 💬 사용법

자연어로 요청하면 스킬이 자동 발동합니다.

```
장관 보고용 계획보고서 초안 잡아줘. 주제는 청년 스마트팜 지원사업.
```

```
이 보도자료 검토해줘 (본문 붙여넣기)
```

```
이 문장 공문서답게 다듬어줘: "다각도의 교육과정 개발 운영으로 민원 역량을 획기적으로 강화"
```

출력은 항상 제안형입니다:

> **원문**: 다각도의 교육과정 개발 운영으로 민원 역량을 획기적으로 강화
> **수정안**: 지자체 민원 현장의 우수 사례를 활용한 교육과정 운영으로 공직자의 민원 대응 역량을 실질적으로 강화 — 이렇게 바꾸면 어떨까요? ('다각도의·획기적'은 실체가 없는 표현이라 구체적 수단·대상으로 바꿨습니다.)

## 🛡️ 철칙

1. **의미 불변** — 사실·수치·고유명사·인용은 100% 보존, 표현과 리듬만 다듬는다.
2. **제안, 교체 아님** — 모든 수정은 원문 → 수정안 대비로 제시, 채택은 사용자가.
3. **팩트 무생성** — 사용자가 주지 않은 수치·인명은 지어내지 않고 `[확인 필요]` 처리 + 확인 필요 팩트 목록 자동 첨부.
4. **공문서 관행 보호** — 개조식 종결(~함/~임), □○-· 기호 계층, 의례 표현은 AI 티가 아니다.
5. **대화로 구체화** — 질문을 쏟아내지 않고 2~3개씩, 뼈대를 먼저 보여주고 피드백으로 발전.

## 📂 구성 (상시 배포판)

```
gov-docs-kr/
├── plugins/gov-docs-core/
│   └── skills/gov-docs-core/
│       ├── SKILL.md                  # 라우팅·워크플로·안전 규칙
│       └── references/
│           ├── report-writing.md     # 보고서 초안·검토 (꾸러미·개조식)
│           ├── press-release.md      # 보도자료 초안·검토
│           ├── protocol-order.md     # 의전 소개 순서 판정
│           ├── report-consulting.md  # 보고 요령 자문
│           ├── common-style.md       # 문장 규칙 + 대체 표현 사전
│           └── style-polish.md       # AI 티 패턴 + 공문서 예외
└── assets/banner.svg
```

개별 배포 모듈(말씀자료)에는 `speech-core.md`(핵심 워크플로) + `speech-types.md`(6유형 각론·견본 전문)가 추가됩니다.

## 🔬 버전

- **v1.0.1** (2026-12) — 마켓플레이스에 `humanize-korean`(im-not-ai, epoko77-ai) 추가. 원저장소를 직접 가리켜 항상 최신판을 받아옴.
- **v1.0.0** (2026-08) — 첫 공개: 보고서·보도자료·검토·다듬기·윤문·의전·자문 7개 기능 상시 배포. 말씀자료 초안 모듈 개별 배포 개시.

---

<p align="center">유용했다면 ⭐ 하나가 큰 힘이 됩니다.</p>
