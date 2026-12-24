# G2 — Audio + Text Plan

## 1. Narration source
**Recommendation: TTS first pass (local, free, offline), user voice for the final if you want it.**

| Option | Why | How |
|---|---|---|
| **A. Local TTS (recommended for G3/G4)** | Zero cost, no upload, instant re-takes when a caption changes; a steady, clear male narrator reads well over 36 s of fast cuts. Already available offline in the video-kit toolset (sherpa-onnx Kokoro TTS, English male voices). | Synthesize the script below to a single 48 kHz mono WAV, trim each line to its cue, mix to stereo. |
| B. Your own voice | Best "creator" authenticity and emotion; the original 2D short used a raw, energetic voice. | Record 48 kHz mono, close mic, then apply the same mix targets as below. |

Style for either: male, 17–22 y/o energy, slightly dark, **175–190 wpm**, hard stop at each shot cut. Keep the last word of each line inside its shot.

## 2. Narration script (36.0 s, 17 lines, matches `draft_captions.srt`)
| Shot | Time (s) | Line (VO) | Caption on screen (1–3 words) |
|---|---|---|---|
| 1 | 0.0–2.0 | "At sixteen, everyone gets a kingdom." | at sixteen, |
| 2 | 2.0–3.8 | "Mine was…" | mine was |
| 3 | 3.8–5.6 | "…destroyed." | destroyed. |
| 4 | 5.6–7.4 | "Zero towers." | zero towers |
| 5 | 7.4–9.4 | "Everyone laughed." | everyone laughed |
| 6 | 9.4–11.0 | "So I trained." | so I trained |
| 7 | 11.0–13.0 | "Then I found it." | I found it |
| 8 | 13.0–15.0 | "A kingdom rebuild system." | a rebuild system |
| 9 | 15.0–17.0 | "Level ten." | level ten |
| 10 | 17.0–18.8 | "Level fifty." | level fifty |
| 11 | 18.8–20.4 | "Level one hundred." | level one hundred |
| 12 | 20.4–22.0 | "Then they saw me." | they saw me |
| 13 | 22.0–24.0 | "My kingdom rose." | my kingdom rose |
| 14 | 24.0–25.8 | "But someone noticed." | someone noticed |
| 15 | 25.8–27.8 | "Too powerful." | too powerful |
| 16 | 27.8–30.2 | "Now he's awake." | he's awake |
| 17 | 30.2–33.0 | "And it's coming." | it's coming |
| 18 | 33.0–36.0 | (music only) | end card: PART 2? · Like & subscribe · for more kingdom stories |

Language: English only → no bilingual SRT needed. Draft SRT: `proof/g2/draft_captions.srt` (17 cues, 0.0 → 33.0 s).
Caption rule check: every cue is 1–3 words, sentence case, Segoe UI Bold **78 px** (≥ 56 px rule), white with 12 px black stroke, center, baseline at y ≈ 1506 (floor 1600 = 320 px bottom safe area).

## 3. On-screen text plan (drawn in post with `scripts/g2_text.py`)
| Element | Style | Where used |
|---|---|---|
| Title lockup | Segoe UI Black 62 / 96 (gold "AT 16...") / 57 px, caps, white + heavy black stroke | Shot 1, 0.0–2.0 s (fades at 2.0) |
| Kingdom notification chip | Dark navy rounded panel, gold 5 px border, gold crown seal, header 24 px bold, headline 40 px black, sub 31 px bold, red tag badge | Shots 1, 2, 3, 5, 7, 8, 10, 11, 13, 14, 15, 16, 17 (timings in shot list) |
| Captions | Segoe UI Bold 78 px, sentence case, 1–3 words | Every shot 1–17 (see SRT) |
| End card | "PART 2?" Segoe UI Black 230 px gold + crimson bar + Bold 56 px "Like & subscribe" + regular 34 px "for more kingdom stories" | Shot 18, 33.0–36.0 s |

Text animation plan for G3/G4: caption pops 90 %→100 % in 4 frames, chip slides in from right 24 px in 6 frames + seal pulse, title slams in on frame 1 (scale 1.06→1.0, 5 frames) so the hook text is fully on screen **inside the first second (0.0–0.3 s)**.

Safe areas (all text): **90 px sides · 120 px top · 320 px bottom**. Verified on `proof/g2/text_style_frame_safeareas.png`; `draw_title` and `draw_caption` assert line widths inside 900 px.
Spelling gate: all strings come from `g2_text.ALL_TEXT`; `compose_g2.py` prints `spelling gate: OK — all on-screen strings are in the approved list` when no unlisted string is used. Manual proofread of title, chips, captions and end card: clean.

## 4. SFX cue list per shot
| Shot | Start (s) | SFX cue(s) | Level (rel. to dialogue) |
|---|---|---|---|
| 1 | 0.00 | Wind bed in; distant crow 0.40; sub boom + title slam 0.05; UI "ding" 1.15 | Wind −22 dB, boom −6, ding −12, crow −20 |
| 2 | 2.00 | Boot steps on stone ×4 (2.0, 2.4, 2.8, 3.2); wind; UI "ding" 2.30 | Steps −16, ding −13 |
| 3 | 3.80 | Heartbeat ×3 (3.9, 4.5, 5.1); UI error buzz 4.00 | Heart −14, buzz −11 |
| 4 | 5.60 | Low wind swell; small debris settle 6.6 | −22 / −18 |
| 5 | 7.40 | Rival laugh (7.4–9.3); crown/cape rustle; gold chime 7.5 | Laugh −8, chime −15 |
| 6 | 9.40 | Armour clink 9.6; halberd butt tap ×2 (9.8, 10.4) | −15 |
| 7 | 11.00 | Rune hum riser 11.0→13.0; sword ring 11.6; thunder roll 12.2; UI chime 11.2 | Hum −12 rising to −6, thunder −10 |
| 8 | 13.00 | Low whoosh up; stone lock clunks ×3 (13.4, 14.0, 14.6); UI level-up chime 13.02 | Whoosh −12, clunks −10, chime −11 |
| 9 | 15.00 | Impact boom 15.25; stone crash + debris 15.3–16.6; shock ring 15.28; UI chime 15.05 | Boom −3 (biggest hit so far), debris −9 |
| 10 | 17.00 | Marching boots ×6 in rhythm; armour; war drum hit 17.05; UI chime 17.02 | Boots −12, drum −7 |
| 11 | 18.80 | Energy beam swell 18.9→20.3; choir stinger 19.4; UI chime 18.82 | Beam −9, choir −8 |
| 12 | 20.40 | Laugh cuts dead 20.4; tense low drone 20.5–22.0; distant thunder 21.4 | Drone −14, thunder −16 |
| 13 | 22.00 | Wind opens up; banner flaps; harp/strings swell; UI chime 22.4 | Swell −8 |
| 14 | 24.00 | Ghost whisper 24.2; sub drop 24.6; UI chime 24.62 | Whisper −14, sub −6 |
| 15 | 25.80 | Deep voice boom 25.9; thunder crack 26.4; stone rumble | Voice −8, thunder −8 |
| 16 | 27.80 | Lightning crack + explosion 28.12; falling stone 28.3–29.6; sword scrape + shield clang 28.0 | Crack/explosion −2, stone −8, shield −11 |
| 17 | 30.20 | Storm wind bed; choir hit 30.3; sub rumble 31.0; reversed cymbal into 33.0 | Wind −16, choir −7 |
| 18 | 33.00 | Music resolves; UI "pop" 33.05; light whoosh tail 33.0–34.0 | Pop −12 |

SFX bus: −6 dB below voice; duck music −8 dB under VO and −4 dB under big SFX hits; side-chain compressor on music keyed by VO.
Sound library: standard cinematic SFX packs (stone impacts, thunder, armour, UI chimes) — no copyrighted music.

## 5. Music
- **Mood arc:** dark-fantasy mystery (0–11 s, sparse low string + solo horn, 104 BPM pulse) → wonder riser when the runes wake (11–20.4 s, synth + choir, builds every 2 s with the levels) → tension drop at the rival's reveal (20.4–22.0 s, drone only) → heroic swell on the restored citadel (22.0–25.8 s) → giant/epic storm theme (25.8–33.0 s, big drums + choir + brass) → clean resolve hit at 33.0 s for the end card.
- **Key / tempo:** D minor, 104 BPM throughout so cuts land on beats (beat grid 0.577 s; big hits at 15.25 s, 28.12 s, 33.0 s are nudged to beat + SFX frame).
- **Mix targets:** integrated loudness **−14.0 LUFS ±0.5** (whole 36.0 s program incl. end card), **true peak ≤ −1.5 dBTP**. Measure with `ffmpeg -i mix.wav -af ebur128=peak=true -f null -` (read `I:` and `Peak:`; also `loudnorm=print_format=json`), fix with two-pass `loudnorm=I=-14:TP=-1.5:LRA=9`, then encode AAC 48 kHz stereo 192 kbps.
- **Deliverable mix (G4):** AAC 48 kHz stereo, 192 kbps, inside MP4 with faststart; 3 stems kept for revisions (VO, SFX, music).

## 6. Export targets (carry-over from G1, applies to G3/G4 exports)
`-pix_fmt yuv420p` (TV range, **not** yuvj420p) · 1080x1920 · 30 fps CFR · H.264 High (`-profile:v high -level 4.1 -preset slow -crf 17`) · AAC 48 kHz stereo · `-movflags +faststart`. stick-it output is full-range yuvj420p, so the post step converts with `scale=in_range=pc:out_range=tv,format=yuv420p` and checks with `scripts/qa_video.py`.
