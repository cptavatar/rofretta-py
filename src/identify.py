#!/usr/bin/env python3
import sys

from detection.VoicingDetector import VoicingDetector

print(VoicingDetector().detect(sys.argv[1]))
