# SCRATCH2 lessons

- L1 (2026-12-02) The watch skill's local engine returns frames only when a video has no captions. The transcript needs a speech backend, and WhisperX fails to install here because download.pytorch.org is blocked. Use `tools/transcribe.py` (faster-whisper, installs from PyPI) instead.
- L2 Hugging Face serves model files from us.aws.cdn.hf.co (Xet CDN) after redirecting from huggingface.co, so allowing huggingface.co alone is not enough.
- L3 faster-whisper's built-in decoder fails with newer PyAV (`metadata_errors` TypeError). Decode with ffmpeg to raw PCM first; the script does this.
- L4 English-only offline recognizers (pocketsphinx) produce garbage on Hinglish. Whisper turbo detected Hindi at 0.97 confidence and transcribed it cleanly.
- L5 Uniform frame sampling can catch a number mid-animation (a counter mid-count-up). Check the settled frame before flagging a mismatch.
- L6 Sampling can miss a slide state. Pull extra frames at timestamps where the narration mentions something not yet seen.
- L7 The Gemini engine uploads the video to Google, and free-tier inputs may be used to improve Google products (check the current Gemini API terms). Use the local engine for internal or client material.
