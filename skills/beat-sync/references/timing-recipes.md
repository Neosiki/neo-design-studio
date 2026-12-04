# beat-sync 출력 → 실제 타이밍 반영 레시피

`beat_analyze.py`가 만드는 JSON 필드를 엔진별로 어떻게 반영하는지 정리한다. 모든 예시는
`python3 scripts/beat_analyze.py music.wav --out beats.json` 결과를 전제로 한다.

## 필드 요약

| 필드 | 의미 | 쓰는 곳 |
|---|---|---|
| `duration_sec` | 전체 길이(초) | 다른 필드 계산의 분모 |
| `tempo_bpm` | 추정 템포 | 참고용, 사람이 청감으로 교차 확인 |
| `beats_sec` | 모든 비트의 초 단위 시각 | 자막 교체, 정밀 타이밍 |
| `beats_pct` | `beats_sec`를 `duration_sec` 대비 %로 환산한 값 | CSS `@keyframes` % |
| `downbeats_sec` | `--beats-per-bar`마다 1마디로 추정한 강박 시각 | 장면전환, 샷 경계 |
| `suggested_cuts_sec` | `--bars-per-cut` 마디마다 컷 제안 | 컷 개수가 적은 쇼츠/하이라이트 |

## 1. CSS 퍼센트 키프레임 (HyperFrames 기본 엔진 / 정적 애니메이션)

goose_art 작업에서 쓴 것과 같은 구조라면(`animation: name <TOTAL>s linear forwards`에
`@keyframes` 안을 % 브레이크포인트로 끊는 방식), 원하는 비트의 `beats_pct` 값을 그대로
전환 시작/종료 지점에 대입한다.

```css
/* 예: 두 번째 다운비트에서 장면이 전환되도록 */
@keyframes sceneSwitch {
  0%   { opacity: 1; }
  18.7% { opacity: 1; }   /* downbeats_sec[1]의 beats_pct 값 */
  20.2% { opacity: 0; }
  100% { opacity: 0; }
}
```

전체 애니메이션 길이(`<TOTAL>s`)가 음악 `duration_sec`과 정확히 같아야 %가 어긋나지 않는다.
다르면 먼저 영상 길이를 음악 길이에 맞추거나, `beats_pct`를 재계산한다
(`beats_sec[i] / 새_TOTAL * 100`).

## 2. OpenFilm `film-plan.json` 샷 경계

OpenFilm 경로(`references/openfilm-backend.md`)를 쓰는 프로젝트라면 `downbeats_sec` 또는
`suggested_cuts_sec`을 각 샷의 시작 시각(`start`)으로 그대로 옮긴다.

```json
{
  "shots": [
    { "id": "shot1", "start": 0.0,   "end": 3.17 },
    { "id": "shot2", "start": 3.17,  "end": 6.34 }
  ]
}
```

`window.film.frame(t)` 계약은 절대 시각 기준이므로 `beats_sec`(초 단위 원본)을 그대로 쓰면 된다.
% 변환이 필요 없다.

## 3. shorts-studio 자막 교체 타이밍

쇼츠 경로(`../shorts-studio/SKILL.md`)의 카라오케·팝·박스 자막은 기본적으로 글자 수로 추정한
근사 타이밍을 쓴다. 배경음악이 있는 쇼츠라면 `beats_sec`을 자막 줄 전환 시각으로 대신 써서
음악과 더 잘 맞출 수 있다. 자막 줄 수와 비트 수가 다르면, 자막 줄마다 가장 가까운
`downbeats_sec` 값을 골라 매칭한다.

## 4. HyperFrames 타임라인 cue

HyperFrames 자체 타임라인 cue 배열을 쓰는 프로젝트라면 `beats_sec`을 cue 시각 배열에
그대로 대입한다. HyperFrames는 누적 스텝이 아니라 절대 시각 계약이므로 추가 변환이
필요 없다(line-art-animation의 누적 스텝 계약과는 다르다 — 섞지 않는다).

## 검수 체크리스트

- [ ] 추정 `tempo_bpm`이 실제로 들었을 때 맞는 느낌인가? (싱코페이션이 강한 곡은 2배/0.5배로
      오탐하는 경우가 흔하다 — 그럴 땐 `beats_sec`을 2로 나누거나 곱해서 재시도)
- [ ] 박자표가 4/4가 아니면 `--beats-per-bar`를 실제 박자에 맞게 바꿔 재실행했는가?
- [ ] 반영한 결과물을 실제로 재생하며, 장면전환이 체감상 비트와 맞는지 한 번은 사람이 확인했는가?
- [ ] 영상 전체 길이와 음악 `duration_sec`이 일치하는가? (다르면 % 값이 어긋난다)
