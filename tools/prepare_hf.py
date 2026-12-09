#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Fevzi Ege Yurtsevenler (AltaySec)
"""Copy the code and license files next to the dataset card in hf/, so the dataset
repository works on its own (python build.py reads data/index.jsonl there)."""
import os
import shutil

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILES = {"LICENSE-DATA.md": "LICENSE-DATA.md", "THIRD_PARTY.md": "THIRD_PARTY.md", "CITATION.cff": "CITATION.cff",
         "LICENSE": "LICENSE-CODE", "build.py": "build.py", "evaluate.py": "evaluate.py", "meta.py": "meta.py",
         "requirements.txt": "requirements.txt", "examples/baselines.py": "examples/baselines.py"}

for src, dst in FILES.items():
    d = os.path.join(ROOT, "hf", dst)
    os.makedirs(os.path.dirname(d), exist_ok=True)
    shutil.copyfile(os.path.join(ROOT, src), d)
    print("hf/" + dst)
