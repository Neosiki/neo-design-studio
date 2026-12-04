# math-explainer 참고 패턴 (Manim)

`scaffold_scene.py`가 만드는 세 가지 뼈대(`formula`/`graph`/`stats`)를 실제 내용으로 채울 때
쓰는 패턴 모음이다. 전부 2026-12-04 기준 Manim Community Edition으로 직접 렌더해 확인했다.

## 해상도/품질 플래그

| 플래그 | 해상도 | fps | 용도 |
|---|---|---|---|
| `-ql` | 480p | 15 | 빠른 미리보기, 레이아웃·타이밍 확인 |
| `-qm` | 720p | 30 | 중간 검토 |
| `-qh` | 1080p | 60 | 최종 납품 기본값 |
| `-qk` | 2160p(4K) | 60 | 고해상도 요청 시 |

`-p`는 렌더 후 바로 재생(헤드리스 환경에서는 생략), `-o <이름>`으로 출력 파일명을 지정한다.

## 자주 쓰는 애니메이션 동사

- `Write(mobject)` — 텍스트/수식을 손글씨처럼 그려 넣는다.
- `Create(mobject)` — 도형·축·그래프 선을 그어서 나타낸다.
- `Transform(a, b)` — a를 b 모양으로 모핑한다(수식 변형의 핵심).
- `FadeIn` / `FadeOut` — 등장/퇴장.
- `Indicate(mobject)` — 강조(살짝 커졌다 돌아옴), 설명 포인트를 짚을 때.
- `Circumscribe(mobject)` — 테두리를 그려 주목시킨다.

## LaTeX 유무에 따른 전략

- `MathTex`/`Tex`는 실제 LaTeX 배포판(texlive 등)과 `dvisvgm`이 필요하다. 이 환경에
  없으면 `python3 scripts/scaffold_scene.py --doctor`가 알려준다.
- LaTeX이 없거나 설치가 어려운 환경이면 수식 대신 `Text`(유니코드 기호 활용) 또는
  `MarkupText`(일부 서식 지원)로 대체한다. 정확한 분수/적분 기호 조판은 포기해야
  하므로, 수식 조판이 핵심인 작업이면 LaTeX 설치를 먼저 권장한다.

## dataviz 색상 규칙 적용

`stats` 뼈대의 `BarChart(bar_colors=...)`처럼 차트에 색을 쓸 때는 `dataviz` 스킬의
색상 공식을 그대로 따른다:

1. 카테고리 색은 고정 순서로만 배정한다(필터로 계열 수가 바뀌어도 순서를 다시 섞지 않는다).
2. 순차(크기) 데이터는 단일 색조의 명도 변화만 쓴다.
3. 발산(양극) 데이터는 두 색조 + 중립 회색 중간값만 쓴다. 중간값에 색을 넣지 않는다.
4. 상태색(양호/경고/심각 등)은 계열 색으로 재사용하지 않는다.

`dataviz`의 `scripts/validate_palette.js`는 Node/브라우저용이라 Manim(Python) 안에서
직접 실행할 수 없다. 따라서 **그 스킬로 먼저 hex 값을 검증한 뒤**, 검증된 값만 Manim
색상 상수로 고정한다:

```python
from manim import ManimColor

# dataviz validate_palette.js로 검증을 통과한 값만 여기 넣는다
CATEGORY_A = ManimColor("#3B82F6")
CATEGORY_B = ManimColor("#14B8A6")
CATEGORY_C = ManimColor("#22C55E")
```

즉석에서 "적당히 예뻐 보이는" hex를 새로 만들지 않는다.

## 나레이션/음악과 결합

Manim 자체에도 `self.add_sound()`가 있지만, 부모 스킬의 기존 음성 파이프라인과
일관성을 맞추려면 다음 순서를 권장한다.

1. Manim으로 무음 MP4를 렌더한다(이 스킬의 범위).
2. 나레이션이 필요하면 `../../scripts/narrate-pipeline.mjs`(대본 → 음성+timeline.json)를 쓴다.
3. 음악/나레이션을 합성할 때는 `../../scripts/mix-voiceover.sh`(영상+보이스오버[+BGM] → 최종 MP4)를 쓴다.
4. 배경음악 비트에 장면 전환을 맞추고 싶으면 `../beat-sync/SKILL.md`로 분석한 타이밍을
   Manim 씬 작성 단계에서 `self.wait(...)` 길이 조절에 미리 반영한다(Manim은 렌더 후
   편집이 아니라 씬 코드 자체의 타이밍을 바꿔야 한다).

## 검수 체크리스트

- [ ] 미리보기(`-ql`)에서 레이아웃·겹침·수식 잘림을 확인했는가?
- [ ] 최종 렌더(`-qh` 이상)를 ffprobe로 해상도/길이/코덱 재확인했는가?
- [ ] 차트가 있다면 dataviz 색상 규칙(카테고리 고정 순서, 상태색 재사용 금지 등)을 지켰는가?
- [ ] 실제 데이터·공식·통계를 썼다면 핵심 원칙 #0에 따라 WebSearch로 사실을 먼저 확인했는가?
- [ ] 새 시각 디자인이면 삼방향 디렉션보드(히어로 프레임 1~2장)로 선택을 받았는가?
