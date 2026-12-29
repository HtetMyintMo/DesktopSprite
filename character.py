import os
import sys
from PyQt6.QtCore import Qt, QTimer, QPoint
from PyQt6.QtGui import QPixmap
from PyQt6.QtWidgets import QApplication, QLabel

# ---------------- SETTINGS ----------------
SPRITES_DIR = "sprites"
POSE_FOLDERS = ["idle", "happy", "surprised"]  # Add your folder names here
FPS = 12                                       # 12 frames per second
FRAME_DELAY_MS = int(1000 / FPS)               # ~83 ms per frame
SCALE_HEIGHT = 250                             # Resize height in pixels (None to keep original size)
# ------------------------------------------


def get_base_dir():
    """Return the folder containing the .exe (if frozen) or character.py (if running via Python)."""
    if getattr(sys, "frozen", False):
        return os.path.dirname(os.path.abspath(sys.executable))
    return os.path.dirname(os.path.abspath(__file__))


class DesktopCharacter(QLabel):
    def __init__(self):
        super().__init__()

        self.base_dir = get_base_dir()
        self.poses = []
        self.pose_names = []
        self.load_poses()

        if not self.poses:
            print("No images found! Check your sprites folder structure.")
            sys.exit(1)

        self.current_pose_index = 0
        self.current_frame_index = 0
        self.drag_offset = QPoint()
        self.is_dragging = False

        self.setWindowFlags(
            Qt.WindowType.FramelessWindowHint
            | Qt.WindowType.WindowStaysOnTopHint
            | Qt.WindowType.Tool
        )
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)

        self.update_frame()

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.next_frame)
        self.timer.start(FRAME_DELAY_MS)

        self.move(200, 200)
        self.show()

    def load_poses(self):
        sprites_root = os.path.join(self.base_dir, SPRITES_DIR)

        for folder in POSE_FOLDERS:
            folder_path = os.path.join(sprites_root, folder)
            if not os.path.isdir(folder_path):
                print(f"Skipping missing folder: {folder_path}")
                continue

            files = sorted(
                f for f in os.listdir(folder_path)
                if f.lower().endswith(".png")
            )

            frames = []
            for file_name in files:
                img_path = os.path.join(folder_path, file_name)
                pixmap = QPixmap(img_path)
                if SCALE_HEIGHT is not None and not pixmap.isNull():
                    pixmap = pixmap.scaledToHeight(
                        SCALE_HEIGHT, Qt.TransformationMode.SmoothTransformation
                    )
                if not pixmap.isNull():
                    frames.append(pixmap)

            if frames:
                self.poses.append(frames)
                self.pose_names.append(folder)
                print(f"Loaded pose '{folder}' with {len(frames)} frames.")

    def update_frame(self):
        current_frames = self.poses[self.current_pose_index]
        pixmap = current_frames[self.current_frame_index]
        self.setPixmap(pixmap)
        self.resize(pixmap.size())

    def next_frame(self):
        current_frames = self.poses[self.current_pose_index]
        self.current_frame_index = (self.current_frame_index + 1) % len(current_frames)
        self.update_frame()

    def next_pose(self):
        self.current_pose_index = (self.current_pose_index + 1) % len(self.poses)
        self.current_frame_index = 0
        self.update_frame()
        print(f"Switched to pose: {self.pose_names[self.current_pose_index]}")

    # --- Mouse Controls ---
    def mousePressEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton:
            self.is_dragging = True
            self.drag_offset = event.globalPosition().toPoint() - self.frameGeometry().topLeft()
            event.accept()
        elif event.button() == Qt.MouseButton.RightButton:
            self.next_pose()
            event.accept()
        elif event.button() == Qt.MouseButton.MiddleButton:
            QApplication.instance().quit()
            event.accept()

    def mouseMoveEvent(self, event):
        if self.is_dragging and (event.buttons() & Qt.MouseButton.LeftButton):
            new_pos = event.globalPosition().toPoint() - self.drag_offset
            self.move(new_pos)
            event.accept()

    def mouseReleaseEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton:
            self.is_dragging = False
            event.accept()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    character = DesktopCharacter()
    sys.exit(app.exec())
