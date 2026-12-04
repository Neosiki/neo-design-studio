# Neo Design Studio

AI 기반 비주얼 디자인·애니메이션 제작 운영 시스템입니다. 기획된 콘텐츠를 구조화하고 문서, 화이트보드 영상, 시각 자료와 검수 결과를 하나의 재현 가능한 작업 흐름으로 관리합니다.

**2026.12.1 · 2026년 12월 고도화**에서 [수학·과학 설명 애니메이션 선택 기능](skills/math-explainer/SKILL.md)과 [비트 동기화 선택 기능](skills/beat-sync/SKILL.md)이 추가됐습니다. 전자는 Manim으로 수식 변형·좌표계·통계 차트 영상을 만들고, 후자는 librosa로 배경음악 비트·템포를 로컬 분석해 장면전환 타이밍을 맞춥니다.

**2026.11.3 · 2026년 11월 2차 고도화**에서 [웹툰 선택 기능](skills/webtoon-studio/SKILL.md)이 추가됐습니다. 4컷·에피소드형 웹툰의 콘티 검사, 컷 그림 마련(Claude가 SVG로 직접 그리기 또는 외부 도구 파일), 말풍선 합성, 세로 스크롤 내보내기를 제공합니다.

**2026.11.1 · 2026년 11월 버전**은 로컬 참조 영상의 컷·자막 영역 변화를 분석하고, 원본과 렌더의 화면·시간·오디오 차이를 대조합니다. 분석 결과에서 편집용 OpenFilm 샷 초안도 생성합니다. [11월 참조 영상 사용법](references/reference-video.md) · [10월 OpenFilm 사용법](docs/OCTOBER_2026_KO.md)

## 주요 기능
| 영역 | 기능 |
|---|---|
| 콘텐츠 제작 | HTML, 문서, 화이트보드 영상, 시각 자료 |
| 작업 운영 | 생성·조회·상태 변경·취소·재시도 |
| 증분 처리 | 입력·IR·자산·산출물 해시와 stale 관리 |
| 검수 | 접근성·조판·보안·스키마 검증과 수정 제안 |
| 변경 관리 | 체크포인트·차이 비교·복구 |
| 연동 | CLI·REST API·MCP. film·handoff 보조 명령은 CLI 전용 |
| 영상 편집 연결 | OpenFilm Studio 선택형 타임라인, locked·overrides·size 보호, 샷 표본 진단 |
| 참조 영상 검수 | 전체 프레임 PTS 기록, 컷·플래시·자막 영역 후보, 원본/렌더 대조, SRT를 연결한 편집용 샷 초안 |
| 프로젝트 전달 | 정적 참조 누락 점검, SHA-256 목록과 재개 안내를 담는 납품 폴더 |
| 디자인 시스템 | 스타일 레지스트리·팔레트·레이아웃 규칙 |

## 선화 애니메이션 선택 기능

펜으로 그린 듯한 SVG 인물·동물과 낮밤 장면은 [선화 스킬](skills/line-art-animation/SKILL.md)을 선택합니다. 일반 영상의 HyperFrames 기본 경로와 OpenFilm 편집 경로는 유지합니다.

- 웹에서는 마우스 상호작용, 단독 MP4에서는 고정 해상도 영상을 제공합니다.
- Windows Chrome 탐색·새 프로젝트 초기화·프레임 캡처·MP4 검증 도우미를 포함합니다.
- Node 22.18 이상과 Chrome을 사용하며, MP4 출력에는 FFmpeg·FFprobe도 필요합니다. 캡처는 15·30·60fps를 지원합니다.
- 원본 MIT 라이브러리의 커밋·해시·라이선스를 함께 보관합니다.

코덱스 대화창에서 다음처럼 요청합니다. PowerShell 명령이 아닙니다.

```text
네오디자인스튜디오 선화 기능으로 새벽 빵집을 만들어줘.
쟁반을 든 제빵사와 창가 고양이. 먼저 인물 한 명을 검토하고,
선정한 뒤 상호작용 웹페이지와 30초 1080p MP4로 확장해줘.
```

환경 점검: `node skills/line-art-animation/scripts/line-art.mjs doctor`.
[실행·캡처 안내](skills/line-art-animation/references/runtime.md)

Codex 수동 설치 예: `git clone https://github.com/Neosiki/neo-design-studio.git ~/.agents/skills/design-studio`.

## 쇼츠 · 한국어 음성 선택 기능

15~45초 세로(9:16) 홍보 영상은 [쇼츠 스킬](skills/shorts-studio/SKILL.md)을 선택합니다. 일반 영상 경로와 삼방향 선택 절차는 유지합니다.

- 대본 → 한국어 음성 → 카라오케·팝·박스 자막(ASS) → BGM 자동 낮춤 합성 → CSV 일괄 제작을 제공합니다.
- 리허설(`--provider silent`)은 네트워크를 쓰지 않습니다. 한국어 무료 음성(`--provider edge`)은 대본 텍스트를 Microsoft Edge 읽어주기 서버로 보내므로 `--yes` 승인이 있어야 실행됩니다. 비공식 클라이언트(edge-tts)라 상업 납품에는 공식 Azure Speech를 권합니다.
- 단어 타이밍은 문장 경계 안에서 글자 수로 추정한 값입니다. Node 18 이상과 FFmpeg(libass)이 필요하며 bash는 필요 없습니다(Windows PowerShell 가능). 기본 자막은 pop입니다.
- 유튜브 업로드·예약 발행은 범위 밖입니다.

[쇼츠 레시피](skills/shorts-studio/references/shorts-9x16.md)

## 웹툰 · 4컷 선택 기능

웹툰·4컷만화는 [웹툰 스킬](skills/webtoon-studio/SKILL.md)을 선택합니다. 일반 디자인 경로와 삼방향 선택 절차는 유지합니다.

- 세 가지 모드: 매장 홍보 4컷(정사각·4:5), 10~30컷 세로 스크롤 에피소드, 4컷 전용.
- 컷 그림은 Claude가 SVG로 직접 그려 렌더하거나(마스코트·사물·음식·배경에 적합), 외부 도구가 만든 파일을 연결합니다. 여기에 말풍선·효과음·실제 로고를 합성하고, 4컷 이미지나 컷 경계에서 나눈 세로 스크롤 이미지로 내보냅니다. 네트워크를 쓰지 않습니다.
- Node 18 이상과 Playwright(Chromium)가 필요합니다. 후기·가격은 대표 확인 자료로만 채웁니다.

[웹툰 레시피](skills/webtoon-studio/references/webtoon-recipes.md)

## 수학·과학 설명 애니메이션 선택 기능

수식 변형, 좌표계·함수 그래프, 통계 차트가 중심인 설명 영상은 [math-explainer 스킬](skills/math-explainer/SKILL.md)을 선택합니다. 일반 영상의 HyperFrames 기본 경로와 삼방향 선택 절차는 유지합니다.

- 렌더러는 Manim(Python+Cairo/OpenGL)이며 HyperFrames/GSAP와 시간 계약이 다릅니다. 완성된 MP4로만 다른 엔진과 합성합니다.
- `scaffold_scene.py`가 수식 변형(`formula`)·좌표계+그래프(`graph`)·통계 차트(`stats`) 세 가지 씬 뼈대를 생성합니다.
- 차트 색상은 `dataviz` 스킬의 색상 공식(카테고리 고정 순서, 상태색 재사용 금지 등)을 그대로 따릅니다.
- Python 3.9 이상, `pip install manim`, FFmpeg가 필요합니다. 실제 수식 조판(`MathTex`/`Tex`)에는 LaTeX 배포판과 `dvisvgm`이 추가로 필요하며, 없으면 `Text`로 대체합니다.

환경 점검: `python3 skills/math-explainer/scripts/scaffold_scene.py --doctor`.
[Manim 레시피](skills/math-explainer/references/manim-recipes.md)

## 비트 동기화 선택 기능

배경음악의 비트·템포에 장면전환·자막·컷 타이밍을 맞추고 싶으면 [beat-sync 스킬](skills/beat-sync/SKILL.md)을 선택합니다. 일반 영상 기본 엔진과 삼방향 절차는 유지합니다.

- `beat_analyze.py`(librosa)가 음악 파일을 **로컬에서만** 분석해 템포·비트·다운비트 시각과 CSS % 변환값을 담은 JSON을 만듭니다. 외부 서버로 전송하지 않으므로 별도 승인이 필요 없습니다.
- 출력 JSON을 CSS `@keyframes` %, OpenFilm `film-plan.json` 샷 경계, shorts-studio 자막 교체 타이밍에 그대로 반영할 수 있습니다.
- Python 3.9 이상, `pip install librosa soundfile`, FFmpeg가 필요합니다.
- 템포가 바뀌는 곡이나 싱코페이션이 강한 곡은 자동 분석을 그대로 믿지 말고 실제로 들으며 확인해야 합니다.

환경 점검: `python3 skills/beat-sync/scripts/beat_analyze.py --doctor`.
[타이밍 반영 레시피](skills/beat-sync/references/timing-recipes.md)

## 저장소 구조
`자산`은 제작 자산, `문서`는 설계·운영 문서, `예시`는 샘플, `스키마`는 데이터 계약을 담습니다. `스크립트`에는 CLI·REST·MCP·렌더링 코드가 있으며 `스타일`과 `테스트`에는 디자인 규칙과 자동 검증 자료가 있습니다. `.github/워크플로우`는 GitHub Actions 설정을 담습니다.

## 시작하기
```bash
npm install
npm test
npm run design -- --help
npm run test:reference
npm run serve
```

서버 기본 주소는 `http://127.0.0.1:7801`입니다.

```bash
curl http://127.0.0.1:7801/health
curl http://127.0.0.1:7801/ops
```

## 검증 결과
2026.11.0에서 기존 회귀 315개, 참조 영상 검사 18개, 기존 브라우저 검사 8개, 참조 보고서·샷 초안 브라우저 검사 3개가 통과했습니다. 참조 영상 검사는 `npm run test:reference`로 실행하며 FFmpeg·FFprobe가 필요합니다. 이어서 `npm run test:reference-browser`로 보고서 이미지, 자막 표시와 샷의 시간 이동을 확인합니다. 기존 OpenFilm 검수는 `npm run test:film-browser`로 실행합니다. 브라우저 검사에는 Playwright·Sharp와 Chromium이 필요합니다.

2026.11.1 선화 기능: 별도 단위 테스트 11개, 기존 회귀 315개, 브라우저 확인 7항목을 통과했습니다. Windows에서 원본 예제의 1920×1080·30fps·1초 H.264 MP4를 실제 출력했습니다. 이는 30초 신규 장면의 제작·전수 검수 완료를 뜻하지 않습니다. 반복 스크린샷은 SVG 상태가 같아도 미세한 픽셀 차이가 있어 픽셀 단위 동일성을 보장하지 않습니다.

## 작업 원칙
프로젝트 초기화 → 작업 계획 → 승인 게이트 → 산출물 생성 → 자동 검수 → 수정 제안 및 미리보기 → 승인·반영 → stale 재검증 순서로 운영합니다. 승인되지 않은 수정은 원본을 변경하지 않고 반영 전 체크포인트를 남깁니다.

## 보안
`.env.example`은 환경변수 형식만 안내합니다. 실제 비밀키는 저장소에 커밋하지 말고 로컬 환경변수 또는 GitHub Actions Secrets에 등록해야 합니다. 자세한 내용은 [`보안.md`](보안.md)를 확인하세요.


<!-- 파일 역할: 프로젝트 전체 개요와 실행 안내 -->


## GitHub 자동화 스킬

자동화 트리거, 품질 게이트, 실제 영상·이미지·실행 샘플은 [GitHub 자동화 README](.github/README.md)에서 확인할 수 있습니다.


## 미디어 바로 보기

GIF·PNG 미리보기와 MP4 원본은 [GitHub 자동화 README](.github/README.md)에서 바로 확인할 수 있습니다.
