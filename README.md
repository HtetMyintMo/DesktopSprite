# DesktopSprite
Lets u have any cute character provided u have the images for it, on your screen to interact with, easy to use, just put in images and run properly. Left click to move, right click to change pose, middle button to exit.

## Features

* **Always-on-top transparent overlay:** Displays PNG sprites with transparent backgrounds over your desktop or windows.
* **Pose-based looping animations:** Organizes frames by pose/emotion and cycles through them at 12 FPS by default.
* **Simple mouse controls:** Drag to move, right-click to cycle poses, and middle-click (scroll wheel) to exit.

## Folder Structure

Create a `sprites` folder in the project root with one subfolder per pose, containing transparent `.png` frames (such as 6 frames per pose for smooth 12 FPS loops):

```text
DesktopSprite/
├── character.py
├── LICENSE
├── README.md
└── sprites/
    ├── idle/
    │   ├── 1.png
    │   ├── 2.png
    │   ├── 3.png
    │   ├── 4.png
    │   ├── 5.png
    │   └── 6.png
    └── happy/
        ├── 1.png
        └── ...
