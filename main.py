#!/usr/bin/env -S uv run
import sys
import warnings
import os

warnings.filterwarnings("ignore")
os.environ["HF_HUB_DISABLE_TELEMETRY"] = "1"
os.environ["HF_HUB_VERBOSITY"] = "error"

import sounddevice as sd
from kokoro import KPipeline

pipeline = KPipeline(lang_code="a", repo_id="hexgrad/Kokoro-82M")

text = sys.stdin.read()

for chunk in pipeline(text, voice="af_heart", speed=1):
    audio = chunk.audio
    sd.play(audio, samplerate=24000)
    sd.wait()
