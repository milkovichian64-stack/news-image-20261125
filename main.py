#!/usr/bin/env python3
"""Entry program for make.fun news-image-20261125.

Writes the entry image to /output/entry.png. The image ships in this
repository as entry.png (drawn programmatically from the day's headlines:
Riyadh tower strike, Huawei verdict, Shenzhou-24, US tariffs, Nvidia,
Colombia rescue, US GDP). No network, fully deterministic: the program
copies those exact bytes on every run.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))


def main() -> None:
    src = os.path.join(HERE, "entry.png")
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(src, "/output/entry.png")


if __name__ == "__main__":
    main()
