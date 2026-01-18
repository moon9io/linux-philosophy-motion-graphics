from manim import *

class DistroSceneV2(Scene):
    def construct(self):
        # Central Kernel
        kernel = Dot(radius=0.5, color=BLUE).set_glow_factor(1)
        kernel_txt = Text("Kernel", font_size=20).next_to(kernel, UP)
        self.add(kernel, kernel_txt)

        distros = [
            {"name": "Arch", "color": BLUE_C, "pos": UP*3},
            {"name": "Debian", "color": RED_E, "pos": DOWN*3},
            {"name": "Mint", "color": GREEN_E, "pos": LEFT*4},
            {"name": "Fedora", "color": BLUE_E, "pos": RIGHT*4}
        ]

        distro_mobs = VGroup()
        lines = VGroup()

        for d in distros:
            # Drawing the logo (simulated line drawing)
            logo = Circle(radius=0.8, color=d["color"], fill_opacity=0.2).move_to(d["pos"])
            name = Text(d["name"], font_size=24).next_to(logo, DOWN)
            
            line = Line(kernel.get_center(), logo.get_center(), color=GRAY, stroke_width=2)
            
            self.play(Create(line), run_time=1)
            self.play(Create(logo), Write(name), run_time=2)
            
            distro_mobs.add(VGroup(logo, name))
            lines.add(line)

        self.wait(2)

        # Data flow animation (Decision making)
        for _ in range(3):
            data_packets = VGroup(*[Dot(color=YELLOW, radius=0.05).move_to(kernel.get_center()) for _ in range(4)])
            self.play(
                *[data_packets[i].animate.move_to(distro_mobs[i][0].get_center()) for i in range(4)],
                run_time=2,
                rate_func=bezier([0, 0, 1, 1])
            )
            self.remove(data_packets)

        # Morphing transition (Mint to Arch)
        self.play(FadeOut(lines), FadeOut(distro_mobs[1:]), distro_mobs[0].animate.move_to(ORIGIN).scale(2))
        self.wait(2)
        
        arch_complex = Triangle(color=BLUE_C).scale(2)
        self.play(Transform(distro_mobs[0][0], arch_complex))
        self.wait(3)
