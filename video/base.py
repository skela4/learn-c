"""Shared base for narrated vertical (9:16) phone lessons. Copy next to the scene file and `from base import *`.

Scene pattern:
    class MyLesson(Lesson):
        VO_DIR = "vo02"            # one <key>.wav per narration line (scripts/kokoro_tts.py)
        def construct(self):
            self.say("00"); self.play(Write(title))
            self.caption("Plain-words caption", YEL, vo="01", hold=False)  # hold=False: action plays under the words
            ...animations...
            self.sync()                                                   # wait for the voice before moving on
"""
from manim import *
import os, wave, glob

config.pixel_width = 720
config.pixel_height = 1280
config.frame_width = 9
config.frame_height = 16
config.frame_rate = 30

BG = "#1C1C1C"
BLUE_ = "#58C4DD"
GREEN_ = "#83C167"
YEL = "#FFFF00"
RED_ = "#FC6255"
ORANGE_ = "#FF9F43"
PURPLE_ = "#C792EA"
MONO = "Adwaita Mono"  # pick an installed mono: fc-list : family | grep -i mono


def T(s, size=40, color=WHITE, **kw):
    return Text(s, font=MONO, font_size=size, color=color, **kw)


class Lesson(Scene):
    VO_DIR = "vo"

    def setup(self):
        self.camera.background_color = ManimColor(BG)  # ManimColor, not str (manim-slides needs .to_hex)
        self.cap, self.vo_end = None, 0
        self.vo = {}
        for f in glob.glob(f"{self.VO_DIR}/*.wav"):
            with wave.open(f) as w:
                self.vo[os.path.basename(f)[:-4]] = w.getnframes() / w.getframerate()

    def say(self, key):
        self.add_sound(f"{self.VO_DIR}/{key}.wav")
        self.vo_end = self.renderer.time + self.vo[key]

    def sync(self, extra=0.3):
        left = self.vo_end - self.renderer.time
        if left > 0:
            self.wait(left + extra)

    def caption(self, text, color=WHITE, vo=None, hold=True):
        """Centered multi-line caption at the bottom; optionally starts a voice line and waits for it."""
        self.sync()
        new = VGroup(*[T(l, 34, color) for l in text.split("\n")]).arrange(DOWN, buff=0.16).move_to(DOWN * 6.3)
        if self.cap is None:
            self.play(FadeIn(new), run_time=0.4)
        else:
            self.play(FadeOut(self.cap, run_time=0.25), FadeIn(new, run_time=0.4))
        self.cap = new
        if vo:
            self.say(vo)
        if hold:
            self.sync()
