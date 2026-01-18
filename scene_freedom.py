from manim import *

class FreedomScene(Scene):
    def construct(self):
        # 1. Richard Stallman Quote
        quote = Text('“عندما لا تملك الكود... أنت لا تملك الجهاز.”', font_size=32, color=YELLOW)
        author = Text("- ريتشارد ستالمان", font_size=24).next_to(quote, DOWN)
        
        self.play(Write(quote))
        self.wait(1)
        self.play(FadeIn(author))
        self.wait(2)
        self.play(FadeOut(quote), FadeOut(author))
        
        # 2. Freedom Concepts
        freedoms = ["حرية التعلم", "حرية التعديل", "حرية المشاركة", "حرية التحكم"]
        group = VGroup()
        for i, f in enumerate(freedoms):
            txt = Text(f, font_size=36, color=BLUE_A)
            txt.shift(UP * (1.5 - i))
            group.add(txt)
            self.play(FadeIn(txt, shift=RIGHT))
            
        self.wait(2)
        
        # 3. Final Message
        self.play(FadeOut(group))
        final_q = Text("أي حرية تريد؟", font_size=60, color=WHITE)
        glow = final_q.copy().set_stroke(WHITE, 10).set_opacity(0.3)
        
        self.play(Write(final_q), FadeIn(glow))
        self.play(Indicate(final_q))
        self.wait(3)
        
        # Fade to black
        self.play(FadeOut(final_q), FadeOut(glow))
        self.wait(1)
