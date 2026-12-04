#!/usr/bin/env python3
"""scaffold_scene.py · Manim 씬 뼈대 생성기 (math-explainer 하부 스킬)

Manim(Community Edition)은 별도 설치가 필요한 Python 라이브러리다. 이 스크립트는
manim 코드를 대신 실행하지 않는다 — Scene 클래스 뼈대 파일만 생성한다. 실제
렌더링은 `manim` CLI로 직접 수행한다 (예: `manim -qh -p scenes/foo.py Foo`).

사용법:
  python3 scaffold_scene.py --doctor
  python3 scaffold_scene.py MyScene --out scenes/my_scene.py
  python3 scaffold_scene.py MyScene --out scenes/my_scene.py --kind graph
  python3 scaffold_scene.py MyScene --out scenes/my_scene.py --kind stats
"""
import argparse
import shutil
import sys

TEMPLATES = {
    "formula": '''\
from manim import *


class {cls}(Scene):
    """수식 변형 예시: Transform으로 한 식에서 다음 식으로 모핑한다."""

    def construct(self):
        title = Text("{cls}", font_size=36).to_edge(UP)
        self.play(Write(title))

        eq1 = MathTex("a^2 + b^2 = c^2")
        eq2 = MathTex("c = \\\\sqrt{{a^2 + b^2}}")
        self.play(Write(eq1))
        self.wait(1)
        self.play(Transform(eq1, eq2))
        self.wait(1)
''',
    "graph": '''\
from manim import *


class {cls}(Scene):
    """좌표계 + 함수 그래프 예시."""

    def construct(self):
        axes = Axes(
            x_range=[-5, 5, 1],
            y_range=[-3, 3, 1],
            axis_config={{"include_numbers": True}},
        )
        graph = axes.plot(lambda x: 0.2 * x ** 2 - 1, color=BLUE)
        label = axes.get_graph_label(graph, label="f(x)=0.2x^2-1")

        self.play(Create(axes))
        self.play(Create(graph), Write(label))
        self.wait(1)
''',
    "stats": '''\
from manim import *


class {cls}(Scene):
    """통계 막대그래프 예시.

    색상은 dataviz 스킬의 카테고리/순차 팔레트에서 미리 검증한 hex 값을
    아래 COLORS에 고정해 넣는다. 여기서 임의로 새 색을 만들지 않는다
    (references/manim-recipes.md의 "dataviz 색상 규칙 적용" 참고).
    """

    COLORS = [BLUE, TEAL, GREEN]  # TODO: dataviz 팔레트 hex로 교체

    def construct(self):
        chart = BarChart(
            values=[3, 7, 5],
            bar_names=["A", "B", "C"],
            y_range=[0, 10, 2],
            bar_colors=self.COLORS,
        )
        self.play(Create(chart))
        self.wait(1)
''',
}


def check_doctor():
    problems = []
    blocking = False
    try:
        import manim  # noqa: F401
    except ImportError:
        problems.append(
            "manim 미설치 → pip install manim "
            "(이 샌드박스에서는 --break-system-packages 필요할 수 있음)"
        )
        blocking = True
    if not shutil.which("ffmpeg"):
        problems.append("ffmpeg 미설치 → apt-get install -y ffmpeg")
        blocking = True
    if not shutil.which("latex") and not shutil.which("pdflatex"):
        problems.append(
            "LaTeX 미발견 (선택 사항) → MathTex/Tex를 쓰려면 texlive 계열 설치 필요. "
            "없으면 수식 대신 Text/MarkupText로 대체한다."
        )
    if problems:
        print("[doctor] 확인 필요:")
        for p in problems:
            print(f"  - {p}")
        return 1 if blocking else 0
    print("[doctor] OK — manim/ffmpeg/LaTeX 모두 사용 가능")
    return 0


def main():
    ap = argparse.ArgumentParser(description="Manim Scene 뼈대 생성")
    ap.add_argument("scene_class", nargs="?", help="생성할 Scene 클래스 이름 (예: MyScene)")
    ap.add_argument("--out", help="출력 .py 경로")
    ap.add_argument(
        "--kind",
        choices=sorted(TEMPLATES.keys()),
        default="formula",
        help="뼈대 종류: formula(수식 변형) / graph(좌표+함수) / stats(통계 차트)",
    )
    ap.add_argument("--doctor", action="store_true", help="의존성 설치 상태만 확인")
    args = ap.parse_args()

    if args.doctor:
        sys.exit(check_doctor())

    if not args.scene_class or not args.out:
        ap.error("scene_class와 --out이 필요합니다 (또는 --doctor)")

    code = TEMPLATES[args.kind].format(cls=args.scene_class)
    with open(args.out, "w", encoding="utf-8") as f:
        f.write(code)
    print(f"[scaffold_scene] 생성됨: {args.out}  (kind={args.kind})")
    print(f"렌더(미리보기): manim -ql -p {args.out} {args.scene_class}")
    print(f"렌더(최종, 1080p60): manim -qh -p {args.out} {args.scene_class}")


if __name__ == "__main__":
    main()
