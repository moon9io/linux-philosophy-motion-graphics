# 🐧 Linux Philosophy Motion Graphics

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Made with Manim](https://img.shields.io/badge/Made%20with-Manim-blue.svg)](https://www.manim.community/)

An automated, high-quality motion graphics project exploring the deep philosophy and technical architecture of Linux. This project was created entirely using code-driven animation to explain why Linux is more than just a "free Windows alternative."

## 🎬 The Video
The final output is a 20-minute deep dive into:
- **The Myth of "Beginner Distros"**: Deconstructing the Windows-centric logic.
- **The Kernel Heartbeat**: A technical visualization of how the Linux Kernel coordinates hardware and software.
- **The Distro Universe**: Dynamic SVG-based animations of Arch, Debian, Mint, and Fedora.
- **The Freedom Manifesto**: Inspired by Richard Stallman's philosophy.

## 🛠️ Skills & Technologies
- **Python**: Core logic and animation scripting.
- **Manim (Mathematical Animation Engine)**: Used for complex geometric transformations, SVG line drawing, and data flow visualizations.
- **FFmpeg**: Advanced video concatenation, audio-video muxing, and bitrate optimization.
- **Sound Design (Pydub)**: Algorithmic generation of background scores and transition sound effects.
- **Linux Systems**: Deep understanding of Kernel operations and distribution philosophies.

## 📊 Project Architecture
```mermaid
graph TD
    A[Philosophy Text] --> B[Manim Scripts]
    B --> C[Scene Rendering]
    C --> D[Audio Synthesis]
    D --> E[FFmpeg Final Muxing]
    E --> F[20-Min Motion Graphic Video]
```

## 🚀 How to Run
1. Install Manim dependencies:
   ```bash
   sudo apt install libcairo2-dev libpango1.0-dev ffmpeg
   pip install manim pydub
   ```
2. Render the scenes:
   ```bash
   manim -ql scene_intro_v2.py IntroSceneV2
   ```
3. Finalize the video:
   ```bash
   python finalize_video_v2.py
   ```

## 📬 Connect with Me
- **GitHub**: [moon9io](https://github.com/moon9io)
- **Project**: [Linux Philosophy Motion Graphics](https://github.com/moon9io/linux-philosophy-motion-graphics)

---
*“When you don't own the code, you don't own the machine.”* - Richard Stallman
