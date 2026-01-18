from manim import *

class IntroScene(Scene):
    def construct(self):
        # 1. Text: "Linux Mint هي أفضل توزيعة للمبتدئين"
        quote = Text("Linux Mint هي أفضل توزيعة للمبتدئين", font_size=36, color=WHITE)
        sub_quote = Text("لأن واجهتها تشبه Windows.", font_size=28, color=GRAY).next_to(quote, DOWN)
        
        self.play(Write(quote))
        self.wait(1)
        self.play(FadeIn(sub_quote))
        self.wait(2)
        
        # 2. Transition to "Soul dying" mood
        self.play(FadeOut(quote), FadeOut(sub_quote))
        
        soul_text = Text("أشعر بجزء من روحي يموت.", font_size=48, color=RED)
        self.play(Write(soul_text))
        self.play(soul_text.animate.set_color(GRAY).scale(0.8), run_time=2)
        
        # Glitch effect simulation
        for _ in range(3):
            self.play(soul_text.animate.shift(LEFT*0.1), run_time=0.05)
            self.play(soul_text.animate.shift(RIGHT*0.2), run_time=0.05)
            self.play(soul_text.animate.shift(LEFT*0.1), run_time=0.05)
            
        self.wait(1)
        self.play(FadeOut(soul_text))
        
        # 3. Philosophy vs Technical
        phil_text = Text("هذا ليس سؤال تقني.", font_size=36)
        self.play(Write(phil_text))
        self.wait(1)
        
        phil_text_2 = Text("هذا سؤال فلسفي.", font_size=48, color=BLUE)
        self.play(Transform(phil_text, phil_text_2))
        self.wait(2)
        self.play(FadeOut(phil_text))
