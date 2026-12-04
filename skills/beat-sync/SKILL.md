---
name: beat-sync
description: >-
  배경음악의 비트·템포를 분석해 애니메이션 장면전환, 쇼츠 자막 교체, OpenFilm 컷 경계 타이밍을 음악에 맞춘다.
  librosa로 로컬에서 비트·다운비트 시각을 뽑아 CSS 퍼센트 키프레임이나 film-plan.json 샷 시작 시각으로 바로 쓸 JSON을 만든다.
  배경음악 없이 만드는 무음 애니메이션이나 내레이션 단독 타이밍에는 적용하지 않는다.
metadata:
  version: "2026.12.1"
  updated: "2026-12-04"
---

# NeoDesign 선택형 비트 동기화 (beat-sync)

배경음악이 있고, 장면전환·컷·자막 교체를 그 음악의 비트에 맞추고 싶을 때만 이 경로를 쓴다.
`librosa`(Python, 로컬 분석 라이브러리)로 비트·템포를 뽑는다. Claude API나 외부 생성 모델이 필요 없고,
**오디오 파일은 로컬에서만 분석되며 어디로도 전송되지 않는다** — Doubao TTS나 Edge 읽어주기처럼 승인이
필요한 클라우드 호출이 아니다.

## 경로와 검토 범위

- 이 기능은 음악 타이밍 계산만 한다. 부모 스킬의 일반 영상 기본 엔진(HyperFrames/GSAP)과 삼방향 선택
  절차는 그대로 유지한다. 새로운 시각 디자인을 만드는 작업이 아니므로 그 자체로 삼방향 관문을 다시
  거치지 않지만, 이 결과를 적용한 영상이 신규 디자인이면 그 영상 쪽에서 삼방향 절차를 따른다.
- line-art-animation(누적 스텝 계약)이나 OpenFilm(`window.film.frame(t)`) 등 다른 엔진의 시간 계약과
  이 스킬이 만드는 초 단위 비트 값을 같은 파일에서 임의로 섞지 않는다. 변환은 아래 "출력을 실제 타이밍에
  반영하는 법"에서 엔진별로 설명한다.

## 작업 순서

1. **환경 확인**: `python3 scripts/beat_analyze.py --doctor` — librosa/soundfile/ffmpeg 설치 여부를 확인한다.
   librosa가 없으면 `pip install librosa soundfile`(이 샌드박스 환경에서는 `--break-system-packages`가
   필요할 수 있다)로 설치한다.
2. **분석 실행**: `python3 scripts/beat_analyze.py <음악파일> --out beats.json`
   - 박자가 4/4박이 아니면 `--beats-per-bar 3`처럼 보정한다.
   - 몇 마디마다 컷을 제안할지는 `--bars-per-cut`으로 조절한다(기본 4마디).
3. **출력 JSON 구조**를 확인한다 (`references/timing-recipes.md`에 각 필드 설명과 변환 예시가 있다):
   - `tempo_bpm`, `duration_sec`
   - `beats_sec` — 모든 비트의 초 단위 시각
   - `beats_pct` — 전체 길이 대비 %. CSS `@keyframes` 브레이크포인트에 그대로 대입 가능
   - `downbeats_sec` — N비트마다 1마디로 추정한 강박 시각
   - `suggested_cuts_sec` — 지정한 마디 수마다 컷 제안 시각
4. **실제 타이밍에 반영**한다. 엔진별 변환 방법은 `references/timing-recipes.md` 참조.
5. **검수**: 자동 분석은 템포가 바뀌는 곡이나 싱코페이션이 강한 곡에서 오탐할 수 있다. 결과를 그대로
   믿지 말고, 최소 한 번은 실제 음악을 들으며 비트 위치가 맞는지 사람이 확인한다. 자동 실행 통과와
   사람의 청감 판독을 같은 것으로 보고하지 않는다.

## 출력을 실제 타이밍에 반영하는 법 (요약)

- **CSS 퍼센트 키프레임(기본 HyperFrames/정적 애니메이션)**: `beats_pct` 값을 `@keyframes` 안의 %
  브레이크포인트에 그대로 대입한다. 오늘 작업한 goose_art류 `animation: name <TOTAL>s linear forwards`
  구조라면, 원하는 비트 하나를 골라 그 비트의 `beats_pct`를 전환 시작/종료 지점으로 쓴다.
- **OpenFilm `film-plan.json`**: `downbeats_sec` 또는 `suggested_cuts_sec`을 각 샷의 시작 시각으로 쓴다.
- **shorts-studio 자막 교체**: `beats_sec`을 자막 줄 전환 타임코드로 써서 카라오케 싱크를 음악에 맞춘다.
- 자세한 코드 예시는 `references/timing-recipes.md` 참조.

## 요청 예시

```text
네오디자인스튜디오의 beat-sync로 이 배경음악(music.wav) 비트를 분석해줘.
4마디마다 장면전환이 되도록 컷 시각을 뽑고,
기존 영상의 CSS 키프레임 %에 반영해줘.
```

납품할 때 beats.json 원본, 반영한 결과물(수정된 HTML/영상), 사람이 직접 들으며 확인한 결과를 구분해서 알린다.
