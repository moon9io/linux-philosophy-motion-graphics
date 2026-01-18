from manim import *

class TechnicalSceneV2(Scene):
    def construct(self):
        # 1. Kernel Definition
        kernel = Circle(radius=1.2, color=BLUE, fill_opacity=0.4)
        kernel_label = Text("Linux Kernel", font_size=24).move_to(kernel.get_center())
        self.play(Create(kernel), Write(kernel_label))
        
        # 2. The 7 Steps Animation
        steps = [
            "1. المتصفح يطلب الفيديو",
            "2. النواة تتواصل مع كرت الشبكة",
            "3. كرت الشبكة يجلب البيانات",
            "4. النواة تمرر البيانات للمتصفح",
            "5. المتصفح يفك تشفير الفيديو",
            "6. النواة ترسل الفيديو لكرت الشاشة",
            "7. كرت الشاشة يعرضه لك"
        ]
        
        step_group = VGroup()
        for i, s in enumerate(steps):
            txt = Text(s, font_size=28, color=WHITE).to_edge(LEFT).shift(DOWN * (i - 3) * 0.8)
            step_group.add(txt)
            
            # Visual pulse from kernel
            pulse = kernel.copy().set_stroke(YELLOW, 8).set_opacity(0)
            self.play(
                Write(txt),
                pulse.animate.scale(2).set_opacity(0.5),
                run_time=1.5
            )
            self.remove(pulse)
            self.wait(1)

        self.wait(3)
        self.play(FadeOut(step_group), FadeOut(kernel), FadeOut(kernel_label))

        # 3. GNU + Linux = Body + Heart
        heart = SVGMobject("assets/logos/arch.svg").scale(0.5).set_color(RED) # Placeholder for heart shape
        body = Rectangle(width=4, height=6, color=WHITE, fill_opacity=0.1)
        
        label_heart = Text("Linux (القلب)", font_size=24, color=RED).next_to(heart, DOWN)
        label_body = Text("GNU (الجسم)", font_size=24, color=WHITE).to_edge(UP)
        
        self.play(Create(body), Write(label_body))
        self.play(FadeIn(heart), Write(label_heart))
        self.wait(4)
        
        full_system = Text("GNU/Linux", font_size=48, color=BLUE_B).move_to(ORIGIN)
        self.play(ReplacementTransform(VGroup(body, heart, label_heart, label_body), full_system))
        self.wait(5)
        self.play(FadeOut(full_system))
