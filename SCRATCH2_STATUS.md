# SCRATCH2 status
Last updated: 2026-12-02

## Purpose
Scratch repo for one-off analysis and reusable tools. Repo is PUBLIC: anything work-related or client-related stays in `private/` (gitignored, lives only in the session container).

## Done
- 2026-12-02: Watched a video (frames + audio). Detailed review kept in `private/`, not pushed.
- 2026-12-02: Added `tools/transcribe.py`: local Hindi/English/Hinglish speech-to-text; audio stays in the container. Tested: pass.
- 2026-12-02: Default cloud environment allowlist extended with 7 Hugging Face hosts for model downloads. Approved by owner.

## Open decisions (owner)
- D1 Make this repo private, or keep work content out of it permanently.
- D2 Gemini API key: not needed now (see LESSONS L7).
- D3 Allow attaching arthurstrikes/claude-playbook so PB items in IDEAS can move there.
- D4 Add a setup script to the Default environment so yt-dlp + faster-whisper come preinstalled.

## Next
- Move PB items to claude-playbook once D3 is allowed.
