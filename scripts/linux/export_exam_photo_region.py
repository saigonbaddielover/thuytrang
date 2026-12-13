#!/usr/bin/env python3
"""Compatibility entry point for shared document tools."""
import runpy
import sys
from pathlib import Path
common=Path(__file__).resolve().parents[1]/"common"
sys.path.insert(0,str(common))
runpy.run_path(str(common/"export_exam_photo_region.py"),run_name="__main__")
