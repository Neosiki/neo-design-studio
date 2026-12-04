---
name: math-explainer
description: >-
  수식 변형, 좌표계·함수 그래프, 통계 차트 등 수학·과학 개념을 설명하는 애니메이션을 Manim으로 만든다.
  강의용 수식 풀이, 통계·물리·화학 개념 시각화처럼 LaTeX 수식과 정밀한 좌표 변환이 중심인 설명 영상에 사용한다.
  시 낭송·브랜드 홍보·제품 데모처럼 수식이 중심이 아닌 일반 모션 그래픽에는 적용하지 않는다 — 그런 작업은
  부모 스킬의 HyperFrames 기본 엔진을 그대로 쓴다.
metadata:
  version: "2026.12.1"
  updated: "2026-12-04"
---

# NeoDesign 선택형 수학·과학 설명 애니메이션 (math-explainer)

수식·그래프·통계 차트가 콘텐츠의 중심일 때만 이 경로를 쓴다. 렌더러는 **Manim**
(Manim Community Edition, Python + Cairo/OpenGL)이며, 부모 스킬의 HyperFrames/GSAP(CSS·JS
기반)와는 완전히 다른 엔진이다. Claude API나 외부 생성 모델은 필요 없다 — 로컬에서 Python
스크립트를 실행해 MP4를 렌더링한다.

## 경로와 검토 범위

- 이 경로는 수식 변형, 좌표계/함수 그래프, 통계 차트가 중심인 영상에만 적용한다. 일반 홍보
  영상·쇼츠·웹툰 등은 부모 스킬의 기본 경로를 그대로 쓴다.
- **새로운 시각 디자인(색/레이아웃/톤)을 정하는 작업이면 핵심 원칙의 삼방향 관문을 그대로
  적용한다** — 예: 다크모드 미니멀 그래프 vs 화이트보드풍 손글씨 수식 vs 컬러풀 교육용, 세
  방향을 실제 렌더링된 정지 프레임(히어로 키프레임 1~2장)으로 비교해 선택받는다. 이미 승인한
  스타일이 있으면 다시 묻지 않는다.
- **차트·그래프가 들어가면 `dataviz` 스킬의 색상 공식을 그대로 따른다**: 카테고리 색은 고정
  순서로만 배정, 순차 색은 단일 색조 명도 변화, 발산 색은 두 색조+중립 회색 중간값, 상태색은
  재사용 금지. `dataviz`의 `scripts/validate_palette.js`는 JavaScript라 Manim(Python) 안에서
  직접 실행할 수 없으므로, **미리 그 스킬로 검증한 hex 값을 Manim의 색상 상수로 고정해 넣는다**
  (즉석에서 새 색을 만들지 않는다).
- 실제 데이터·공식·통계 수치를 다루는 영상이면 핵심 원칙 #0(가설보다 앞선 사실 검증)을 먼저
  적용한다 — WebSearch로 확인 후 작업한다.
- 다른 엔진(HyperFrames/line-art-animation/OpenFilm)과 시간 계약을 같은 파일에 섞지 않는다.
  Manim 씬은 `self.play()`로 순차 재생을 쌓는 자체 계약이며, 완성된 MP4로 추출한 뒤에만
  다른 엔진의 미디어 클립(트랙)으로 합성한다.

## 작업 순서

1. **환경 확인**: `python3 scripts/scaffold_scene.py --doctor` — manim/ffmpeg/LaTeX 설치 여부를
   확인한다. manim이 없으면 `pip install manim`(이 샌드박스에서는 `--break-system-packages`가
   필요할 수 있다)으로 설치한다. LaTeX(texlive 등)이 없어도 동작은 하지만 `MathTex`/`Tex`
   (진짜 수식 조판)를 못 쓰고 `Text`/`MarkupText`로 대체해야 한다 — 수식이 핵심인 작업이면
   LaTeX 설치를 먼저 권장한다.
2. **씬 뼈대 생성**: `python3 scripts/scaffold_scene.py <SceneClass이름> --out scenes/<이름>.py
   --kind formula|graph|stats` — 수식 변형(`formula`), 좌표계+함수 그래프(`graph`), 통계
   막대그래프(`stats`) 중 콘텐츠에 맞는 뼈대를 고른다. 자세한 코드 패턴은
   `references/manim-recipes.md` 참조.
3. **내용 채우기**: 뼈대의 `construct()` 안에서 실제 수식·데이터·라벨로 교체한다. 플레이스홀더
   데이터를 실제 데이터처럼 지어내지 않는다 — 데이터가 없으면 "실제 데이터 제공 전" 주석으로
   남긴다.
4. **미리보기 렌더**: `manim -ql -p scenes/<이름>.py <SceneClass>` (480p15, 빠른 확인용).
   레이아웃·겹침·타이밍을 확인한 뒤 최종 렌더로 넘어간다.
5. **최종 렌더**: `manim -qh -p scenes/<이름>.py <SceneClass>` (1080p60). 4K가 필요하면 `-qk`.
   해상도/프레임레이트 전체 표는 `references/manim-recipes.md` 참조.
6. **검수**: 렌더된 mp4를 ffprobe로 해상도·길이·코덱 확인. 수식이 화면 밖으로 잘리거나
   겹치는 구간이 없는지 프레임을 몇 장 추출해 눈으로 확인한다. 미리보기 렌더 통과를 최종
   렌더 검수 완료로 보고하지 않는다.
7. **다른 엔진과 합성**: 이 MP4는 완성된 클립으로만 다룬다. OpenFilm 타임라인의 한 트랙으로
   넣거나, HyperFrames 영상의 한 구간을 대체하는 별도 클립으로 쓴다. 나레이션을 더하려면
   Manim 자체 오디오 기능 대신 `../../scripts/narrate-pipeline.mjs` + `../../scripts/mix-voiceover.sh`
   (부모 스킬의 기존 음성 파이프라인)를 재사용해 일관성을 유지한다.

## 요청 예시

```text
네오디자인스튜디오의 math-explainer로
이차함수 y = 0.2x² - 1의 그래프가 그려지는 20초 설명 영상을 만들어줘.
축과 함수, 라벨이 순서대로 나타나야 해. 1080p로 렌더링해줘.
```

납품할 때 씬 소스(.py), 최종 MP4의 실제 사양(해상도/길이/코덱), 미리보기와 최종 렌더의 검수
결과, LaTeX 유무에 따른 제약을 구분해서 알린다. 애니메이션 결과물이므로 부모 스킬의 기본
워터마크 규칙("Created by 디자인 스튜디오")이 그대로 적용된다.
