from base import *

CODE = ["int a = 3;", "int b = a + 2;", "a = a * b;", "b = b - 1;", 'printf("%d %d", a, b);']


class L01(Lesson):
    VO_DIR = "vo01"

    def box(self, name, x):
        sq = RoundedRectangle(width=2.6, height=2.0, corner_radius=0.2, color=BLUE_, stroke_width=5).move_to([x, -1.2, 0])
        lab = T("int " + name, 30, GREY_B).next_to(sq, DOWN, buff=0.25)
        return sq, lab

    def put(self, sq, old, val, color=GREEN_):
        new = T(str(val), 64, WHITE).move_to(sq)
        anims = [FadeIn(new, shift=DOWN * 0.6), sq.animate.set_color(color)]
        if old is not None:
            anims.append(old.animate.shift(RIGHT * 3 + UP * 1.5).set_opacity(0))
        self.play(*anims, run_time=0.9)
        self.play(sq.animate.set_color(BLUE_), run_time=0.4)
        return new

    def guess(self):
        # 3-second "pause and guess" countdown under the code
        for n in (3, 2, 1):
            c = T(f"guess… {n}", 36, YEL).move_to(DOWN * 4.2)
            self.add(c); self.wait(0.8); self.remove(c)

    def construct(self):
        title = T("A variable is a box", 48, YEL).move_to(UP * 6.6)
        self.say("00"); self.play(Write(title), run_time=1.2); self.sync()

        code = VGroup(*[T(l, 32) for l in CODE]).arrange(DOWN, aligned_edge=LEFT, buff=0.28).move_to(UP * 3.6)
        code.set_opacity(0.35)
        self.play(FadeIn(code), run_time=0.6)
        hl = SurroundingRectangle(code[0], color=YEL, buff=0.12)

        def focus(k):
            code[k].set_opacity(1)
            return hl.animate.become(SurroundingRectangle(code[k], color=YEL, buff=0.12))

        ram = T("memory (RAM)", 26, GREY_B).move_to(UP * 1.0)
        sa, la = self.box("a", -1.8)
        sb, lb = self.box("b", 1.8)

        # line 1
        code[0].set_opacity(1)
        self.caption("make a box named a\nput 3 inside", vo="01", hold=False)
        self.play(Create(hl), FadeIn(ram), Create(sa), FadeIn(la), run_time=1.0)
        va = self.put(sa, None, 3)
        self.sync()

        # line 2
        self.caption("b = a + 2  →  ?", YEL, vo="02", hold=False)
        self.play(focus(1), Create(sb), FadeIn(lb), run_time=0.6)
        self.sync()
        self.guess()
        self.caption("read a (3) + 2 = 5\nb keeps the number,\nnot the formula", vo="03", hold=False)
        self.play(Indicate(va, color=YEL), run_time=0.8)
        vb = self.put(sb, None, 5)
        self.sync()

        # line 3
        self.caption("a = a * b  →  ?\n(or is it an error?)", YEL, vo="04", hold=False)
        self.play(focus(2), run_time=0.5)
        self.sync()
        self.guess()
        self.caption("= means: compute the right,\nTHEN store in the left box", vo="05", hold=False)
        calc = T("3 × 5 = 15", 40, YEL).move_to(DOWN * 4.2)
        self.play(Indicate(va, color=YEL), Indicate(vb, color=YEL), FadeIn(calc), run_time=1.0)
        va = self.put(sa, va, 15)
        self.play(FadeOut(calc), run_time=0.3)
        self.sync()

        # line 4
        self.caption("b = b - 1  →  ?", YEL, vo="06", hold=False)
        self.play(focus(3), run_time=0.5)
        self.sync()
        self.guess()
        self.caption("read 5, minus 1, write 4 back", vo="07", hold=False)
        vb = self.put(sb, vb, 4)
        self.sync()

        # line 5
        term = RoundedRectangle(width=7.6, height=1.8, corner_radius=0.15, color=GREY_D, fill_color=BLACK, fill_opacity=1).move_to(DOWN * 4.0)
        out = VGroup(T("$ ./a.out", 34, GREY_B), T("15 4", 44, GREEN_)).arrange(DOWN, buff=0.15).move_to(term)
        self.caption("mission: a * b  →  a + b\npredict, then run it", ORANGE_, vo="08", hold=False)
        self.play(focus(4), FadeIn(term), Write(out), run_time=1.2)
        self.sync(1.5)
