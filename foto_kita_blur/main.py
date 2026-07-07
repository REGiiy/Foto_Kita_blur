"""
main.py
-------
Entry point aplikasi Peace Blur Cam.
"""

from .camera_app import PeaceBlurCameraApp


def main():
    app = PeaceBlurCameraApp()
    app.run()


if __name__ == "__main__":
    main()