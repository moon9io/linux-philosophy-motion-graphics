from manim import *
import numpy as np

class IntroSceneV2(Scene):
    def construct(self):
        # Background subtle grid
        grid = NumberPlane(background_line_style={"stroke_opacity": 0.1})
        self.add(grid)

        # 1. The Myth
        myth_text = Text("“Linux Mint هي أفضل توزيعة للمبتدئين”", font_size=42, color=WHITE)
        reason_text = Text("لأن واجهتها تشبه Windows.", font_size=32, color=GRAY).next_to(myth_text, DOWN)
        
        self.play(Write(myth_text), run_time=3)
        self.play(FadeIn(reason_text, shift=UP), run_time=2)
        self.wait(5) # Giving time for the narration
        
        # 2. The Reaction (Soul Dying)
        self.play(myth_text.animate.set_color(RED), reason_text.animate.set_color(RED_E))
        
        soul_dying = Text("أشعر بجزء من روحي يموت.", font_size=50, color=GREY_D)
        self.play(ReplacementTransform(VGroup(myth_text, reason_text), soul_dying))
        
        # Glitch Effect
        for _ in range(10):
            self.play(
                soul_dying.animate.shift(np.random.uniform(-0.2, 0.2, 3)),
                run_time=0.1,
                rate_func=wiggle
            )
        
        self.play(soul_dying.animate.scale(0.5).set_opacity(0.2), run_time=4)
        self.wait(2)
        self.play(FadeOut(soul_dying))

        # 3. The Real Question
        question = Text("لماذا تريد استخدام Linux من الأساس؟", font_size=40, color=BLUE_B)
        underline = Underline(question, color=BLUE_E)
        
        self.play(Create(underline), Write(question), run_time=4)
        self.wait(5)
        
        # Transition to Technical
        self.play(FadeOut(question), FadeOut(underline))
        self.wait(1)
