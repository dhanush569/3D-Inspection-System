"""Start the inspection application.
   python run.py          -> real RealSense D457 (starts even if the camera is missing; use the Connectivity tab)
   python run.py --sim    -> simulated camera, no hardware needed"""
import argparse


def main():
    ap = argparse.ArgumentParser(description="3D Vision Inspection System")
    ap.add_argument("--sim", action="store_true", help="use the built-in simulated camera")
    args = ap.parse_args()

    from app import config
    from app.camera import connect
    from app.controller import Controller
    from app.gui import App

    config.ensure_dirs()
    settings = config.load_settings()
    cam, err = connect(settings, force_sim=args.sim)
    if err:
        print("Camera not connected:", err)
    App(Controller(cam, settings)).mainloop()


if __name__ == "__main__":
    main()