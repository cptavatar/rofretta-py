#!/usr/bin/env python3
from detection.VoicingDetector import VoicingDetector
import sys

print(VoicingDetector().detect(sys.argv[1]))
