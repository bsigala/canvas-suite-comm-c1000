# Canvas_Suite — COMM C1000 Course Package

Generated course content and import runbooks for the **COMM C1000: Public Speaking** Canvas course (Rio Hondo College, Fall 2026). 800-point mastery architecture, ZTC OER framework, Title 5 RSI weekly touchpoints.

---

## What's in this package

| Area | Files |
| :--- | :--- |
| **Course pages** | `Home_Page.html`, `Syllabus.html`, `Opening_Announcement.html`, `Profile_Page.html`, discussion etiquette/icebreaker |
| **Week modules** | 16 × `Week_XX_Overview.html` (two themes under `Individual_Pages/`) |
| **Grading rubrics** | 10 × `Rubric_*.html` (reconcile to 800 pts) |
| **Assignments & discussions** | 4 × `Assignment_Speech_*.html`, 4 × `Discussion_Module_*.html` |
| **Audio** | `Audio_Assets/` — 16 weekly touchpoints (mp3 + m4a), 2 greetings, player snippets |
| **Transcripts** | `Transcripts/` — a .txt and .html transcript for every recording (16 weekly touchpoints, 2 greetings, welcome video); each week's transcript also appears under its audio player |
| **Quizzes** | `COMM_C1000_Chapters_1-5_Quiz_QTI.zip`, `COMM_C1000_Chapters_6-16_Quiz_QTI.zip` (imported separately) |
| **One-click import** | `COMM_C1000_Course_Export.imscc` — modules, pages, assignments, **and audio** in one step |
| **Single source of truth** | `course_data.py` — weeks, rubrics, assignments, discussions, module layout |
| **Build** | `build.py` — regenerate everything + 800-point reconciliation |
| **Generators** | `generate_*.py`, `clone_voice_and_regenerate.py` |

## How it works

`course_data.py` is the single source of truth: all 16 weeks, 10 rubrics (800 pts), 4 speech assignments, 5 discussions, and the module layout. Every generator reads it. Edit `course_data.py`, then rebuild:

```bash
python3 build.py          # transcripts + pages + rubrics + cartridge (deterministic)
python3 build.py --all    # + quiz QTI zips and audio TTS (needs API keys)
```

The cartridge (`generate_canvas_cartridge.py`) bundles the 16 weekly audio touchpoints and rewires their players with Canvas's `$IMS-CC-FILEBASE$` token, so audio works immediately after import — no manual upload or `src` swap.

## Deployment

**Fast path (recommended):**

1. Import `COMM_C1000_Course_Export.imscc` (Settings → Import Course Content → Common Cartridge). Recreates the 17 modules, all pages, the 4 speech Assignments (100/100/150/50 pts), the syllabus, and working audio players.
2. Import both QTI quiz zips (the only thing not bundled).

**Manual fallback:** `CANVAS_MODULES_IMPORT_CHECKLIST.md` (paste pages by hand) and `CANVAS_DEPLOYMENT_CHECKLIST.md` (audio upload + `src` swap + quiz import) remain for the paste-pages path only.

---

## Voice cloning (optional)

`clone_voice_and_regenerate.py` re-renders the 2 greetings **and all 16 weekly touchpoints** in a cloned voice, in place. After re-rendering, rerun `python3 generate_canvas_cartridge.py` to re-bundle the new audio, then re-import the cartridge. Requires `ELEVENLABS_API_KEY=sk_...` in your environment or in an env file (an Instant Voice Cloning paid plan is required).

---

## Accessibility

Every narrated recording has a word-for-word transcript. The narration scripts live in `course_data.py`, and both the TTS generators and `generate_transcripts.py` read from that same text, so a transcript can never drift from its audio.

- Each `Week_XX_Overview.html` (both themes) shows a collapsible **Read the transcript** panel directly under the audio player. It travels with the page into the Canvas cartridge.
- The greeting player snippets in `Audio_Assets/*.player.html` include their transcripts.
- `Transcripts/` holds standalone .txt and printable .html copies for students who want to download or print them.
- YouTube embeds use `youtube-nocookie.com` (privacy-enhanced mode).

This supports WCAG 2.1 SC 1.2.1 (audio-only content) and the POCR accessibility criteria.

## Requirements

- Python 3.9+ (standard library only for `build.py`, pages, rubrics, transcripts and the cartridge)
- For audio (`build.py --all` and the voice tools): `ffmpeg`, plus an ElevenLabs and/or Google Gemini API key. The Gemini fallback needs `pip install google-genai`, and `create_instant_voice_clone.py` needs `pip install requests`. The quiz QTI generators need no key.
- Optional for checks: `playwright` to render pages headlessly

### Configuration

All paths are relative to the repo folder, so the project runs from any location. API keys are read from environment variables first:

| Variable | Used for |
| :--- | :--- |
| `ELEVENLABS_API_KEY` | ElevenLabs voice synthesis and cloning |
| `GOOGLE_GENAI_API_KEY` | Gemini TTS fallback |
| `CANVAS_SUITE_ENV_FILE` | Optional path to a `.env` file holding the keys above (defaults to `~/genkit-huggingface-project/.env`) |
| `WELCOME_VIDEO_IMAGE` | Optional photo used by `generate_welcome_video.py` |

Keys are never printed or committed.

## Adapt this for your own course

The package is built to be reused. To make it yours:

1. **Edit `course_data.py`.** Change the 16 `WEEKS` (title, intent, reading, deliverables, page and audio scripts), the rubrics and points, the assignments, and the module layout. Update `GREETINGS` and `WELCOME_VIDEO_SCRIPT` with your own welcome.
2. **Swap names and branding.** Search the HTML templates in `generate_individual_pages.py` and the root `*.html` pages for the instructor name and college, and replace them.
3. **Rebuild.** Run `python3 build.py`. The point reconciliation tells you if your rubric totals do not add up.
4. **Generate audio (optional).** Whenever you change a script, re-record every affected file before importing, or students will hear old audio next to new transcripts. Set an API key and run `python3 build.py --all` for the weekly touchpoints; run `python3 generate_elevenlabs_greeting.py` and `python3 generate_welcome_video.py` for the greetings and welcome video. If you record your own, replace both the .mp3 and the .m4a with the same names in `Audio_Assets/`. Finish with `python3 build.py` so the cartridge bundles the new files. Transcripts regenerate from your scripts either way.
5. **Import** `COMM_C1000_Course_Export.imscc` into a Canvas sandbox first, check it, then into your live shell.

## License

MIT. See `LICENSE`.
