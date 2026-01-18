from manim import *

class TechnicalScene(Scene):
    def construct(self):
        # 1. Kernel as Heart
        kernel_circle = Circle(radius=1.5, color=BLUE, fill_opacity=0.3)
        kernel_text = Text("Linux Kernel", font_size=30).move_to(kernel_circle.get_center())
        kernel_group = VGroup(kernel_circle, kernel_text)
        
        self.play(Create(kernel_circle), Write(kernel_text))
        self.wait(1)
        
        # Heartbeat animation
        self.play(kernel_group.animate.scale(1.1), run_time=0.5)
        self.play(kernel_group.animate.scale(1/1.1), run_time=0.5)
        
        # 2. Distros as Satellites
        distros = ["Mint", "Arch", "Debian", "Fedora"]
        colors = [GREEN, BLUE_C, RED, BLUE_E]
        distro_mobs = VGroup()
        
        for i, name in enumerate(distros):
            angle = i * (360 / len(distros)) * DEGREES
            pos = 3.5 * np.array([np.cos(angle), np.sin(angle), 0])
            
            # Use simple shapes as placeholders for SVG logos in this script
            logo = Square(side_length=1, color=colors[i], fill_opacity=0.5).move_to(pos)
            label = Text(name, font_size=24).next_to(logo, DOWN)
            distro_mobs.add(VGroup(logo, label))
            
            # Line connecting to kernel
            line = Line(kernel_circle.get_edge_center(pos), logo.get_edge_center(-pos), color=GRAY)
            self.play(Create(logo), Write(label), Create(line))
            
        self.wait(2)
        
        # 3. Data Flow Animation
        for _ in range(2):
            dots = VGroup(*[Dot(color=YELLOW).move_to(kernel_circle.get_center()) for _ in range(len(distros))])
            self.play(
                *[dots[i].animate.move_to(distro_mobs[i][0].get_center()) for i in range(len(distros))],
                run_time=1.5,
                rate_func=linear
            )
            self.remove(dots)
            
        self.wait(2)
        
        # 4. Morphing Example (Mint to Arch)
        self.play(FadeOut(distro_mobs[1:]), FadeOut(kernel_group), distro_mobs[0].animate.move_to(ORIGIN).scale(2))
        mint_label = distro_mobs[0][1]
        arch_label = Text("Arch Linux", font_size=48, color=BLUE_C)
        
        self.play(Transform(distro_mobs[0][0], Triangle(color=BLUE_C).scale(1.5)), Transform(mint_label, arch_label))
        self.wait(2)
