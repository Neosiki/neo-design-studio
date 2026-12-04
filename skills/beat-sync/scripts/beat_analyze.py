#!/usr/bin/env python3
"""beat_analyze.py · 음악 비트/템포 분석 (librosa 기반)

NeoDesign beat-sync 하부 스킬의 분석 도구. 로컬에서만 동작하며 외부 서버로
아무것도 전송하지 않는다. librosa가 설치되어 있어야 한다 (이 저장소에는
번들되어 있지 않다 — THIRD_PARTY_NOTICES.md 참고).

사용법:
  python3 beat_analyze.py --doctor
  python3 beat_analyze.py music.wav --out beats.json
  python3 beat_analyze.py music.wav --out beats.json --beats-per-bar 3 --bars-per-cut 4

출력 (--out 파일, 또는 --out 생략 시 stdout):
  {
    "source": "music.wav",
    "duration_sec": 40.0,
    "tempo_bpm": 92.3,
    "beats_sec": [0.65, 1.28, ...],
    "beats_pct": [1.625, 3.2, ...],        # duration 대비 %, CSS 키프레임에 바로 사용
    "downbeats_sec": [0.65, 3.17, ...],    # beats-per-bar마다 1마디로 추정한 강박 시각
    "suggested_cuts_sec": [0.65, 5.69, ...] # bars-per-cut 마디마다 컷 제안
  }

한계:
  - 템포가 바뀌는 곡, 싱코페이션이 강한 곡은 오탐할 수 있다. 자동 분석 결과를
    그대로 믿지 말고 한 번은 실제로 들으며 확인한다.
  - 다운비트는 "N번째 비트마다 1마디"로 추정한 값이지, 실제 박자표를 읽은 것이
    아니다. 4/4박이 아닌 곡은 --beats-per-bar로 보정한다.
"""
import argparse
import json
import shutil
import sys


def check_doctor():
    problems = []
    try:
        import librosa  # noqa: F401
    except ImportError:
        problems.append(
            "librosa 미설치 → pip install librosa soundfile "
            "(이 샌드박스에서는 --break-system-packages 필요할 수 있음)"
        )
    try:
        import soundfile  # noqa: F401
    except ImportError:
        problems.append("soundfile 미설치 → pip install soundfile")
    if not shutil.which("ffmpeg"):
        problems.append("ffmpeg 미설치 → apt-get install -y ffmpeg (또는 brew install ffmpeg)")
    if problems:
        print("[doctor] 문제 발견:")
        for p in problems:
            print(f"  - {p}")
        return 1
    print("[doctor] OK — librosa/soundfile/ffmpeg 모두 사용 가능")
    return 0


def analyze(path, beats_per_bar=4, bars_per_cut=4):
    import librosa

    y, sr = librosa.load(path, sr=None, mono=True)
    duration = float(librosa.get_duration(y=y, sr=sr))
    tempo, beat_frames = librosa.beat.beat_track(y=y, sr=sr)
    beat_times = librosa.frames_to_time(beat_frames, sr=sr).tolist()

    try:
        tempo_val = float(tempo)
    except TypeError:
        tempo_val = float(tempo[0]) if len(tempo) else 0.0

    downbeats = beat_times[0::max(1, beats_per_bar)]
    cut_step = max(1, beats_per_bar * bars_per_cut)
    suggested_cuts = beat_times[0::cut_step]

    beats_pct = (
        [round((t / duration) * 100, 3) for t in beat_times] if duration > 0 else []
    )

    return {
        "source": path,
        "duration_sec": round(duration, 3),
        "tempo_bpm": round(tempo_val, 2),
        "beats_sec": [round(t, 3) for t in beat_times],
        "beats_pct": beats_pct,
        "downbeats_sec": [round(t, 3) for t in downbeats],
        "suggested_cuts_sec": [round(t, 3) for t in suggested_cuts],
    }


def main():
    ap = argparse.ArgumentParser(description="librosa 기반 음악 비트/템포 분석")
    ap.add_argument("audio", nargs="?", help="분석할 오디오 파일 (wav/mp3 등)")
    ap.add_argument("--out", help="결과 JSON 저장 경로 (생략 시 stdout)")
    ap.add_argument(
        "--beats-per-bar", type=int, default=4, help="한 마디의 비트 수 (기본 4/4박=4)"
    )
    ap.add_argument(
        "--bars-per-cut", type=int, default=4, help="몇 마디마다 컷을 제안할지 (기본 4마디)"
    )
    ap.add_argument("--doctor", action="store_true", help="의존성 설치 상태만 확인하고 종료")
    args = ap.parse_args()

    if args.doctor:
        sys.exit(check_doctor())

    if not args.audio:
        ap.error("오디오 파일 경로가 필요합니다 (또는 --doctor)")

    result = analyze(
        args.audio, beats_per_bar=args.beats_per_bar, bars_per_cut=args.bars_per_cut
    )

    out_json = json.dumps(result, ensure_ascii=False, indent=2)
    if args.out:
        with open(args.out, "w", encoding="utf-8") as f:
            f.write(out_json)
        print(
            f"[beat_analyze] 저장됨: {args.out}  "
            f"(tempo={result['tempo_bpm']} BPM, beats={len(result['beats_sec'])}개)"
        )
    else:
        print(out_json)


if __name__ == "__main__":
    main()
