#!/usr/bin/env python3
"""Write a transcript (.txt and .html) for every narrated asset.

Covers the 16 weekly RSI audio touchpoints, the two instructor greetings,
and the welcome video. Output goes to Transcripts/. The text comes straight
from course_data.py, which is also what the TTS scripts read, so audio and
transcript can never drift apart.

Usage:
  python3 generate_transcripts.py
"""

import os

import course_data as cd
from transcripts import standalone_page

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = os.path.join(BASE_DIR, "Transcripts")


def items():
    for w in cd.WEEKS:
        yield ("week_%02d_rsi_touchpoint" % w["week"],
               "Week %d: %s" % (w["week"], w["title"]), w["audio_script"])
    for g in cd.GREETINGS:
        yield (g["slug"], g["label"], g["script"])
    yield ("welcome_greeting_video", "Welcome Video Greeting", cd.WELCOME_VIDEO_SCRIPT)


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    n = 0
    for slug, title, text in items():
        with open(os.path.join(OUT_DIR, slug + "_transcript.txt"), "w", encoding="utf-8") as f:
            f.write("Transcript: %s\nCOMM C1000 Public Speaking, Rio Hondo College\n\n%s\n" % (title, text.strip()))
        with open(os.path.join(OUT_DIR, slug + "_transcript.html"), "w", encoding="utf-8") as f:
            f.write(standalone_page(text, title))
        n += 1
    print("✓ Wrote %d transcripts (.txt + .html) to %s" % (n, OUT_DIR))

    # Refresh the greeting player snippets so each carries its transcript.
    # This only rewrites the HTML snippet; it never calls a TTS service.
    from generate_elevenlabs_greeting import AUDIO_DIR, write_player_html
    for g in cd.GREETINGS:
        slug = g["slug"]
        m4a = slug + ".m4a" if os.path.exists(os.path.join(AUDIO_DIR, slug + ".m4a")) else slug + ".mp3"
        write_player_html(slug, g["label"], slug + ".mp3", m4a, script=g["script"])
    print("✓ Refreshed %d greeting player snippets with transcripts" % len(cd.GREETINGS))

    # Cloned-voice greetings (made by clone_voice_and_regenerate.py) get the
    # same treatment, keeping their *_cloned audio filenames.
    cloned = [g for g in cd.GREETINGS if os.path.exists(os.path.join(AUDIO_DIR, g["slug"] + "_cloned.mp3"))]
    if cloned:
        from clone_voice_and_regenerate import write_player_html as write_cloned
        for g in cloned:
            slug = g["slug"] + "_cloned"
            m4a = slug + ".m4a" if os.path.exists(os.path.join(AUDIO_DIR, slug + ".m4a")) else slug + ".mp3"
            write_cloned(g["slug"], g["label"], slug + ".mp3", m4a, script=g["script"])
        print("✓ Refreshed %d cloned-voice greeting snippets with transcripts" % len(cloned))


if __name__ == "__main__":
    main()
