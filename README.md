# DirectBible-Audio

Verified prerecorded Scripture audio book packs for [DirectBible](https://darethehair.github.io/DirectBible/).

## Recorded English — Darethehair

The [first public release](https://github.com/darethehair/DirectBible-Audio/releases/tag/recorded-english-v1) contains one downloadable ZIP per book:

| Textual witness | Books | Recordings | ZIP bytes |
| --- | ---: | ---: | ---: |
| Hebrew/Aramaic MT (Direct English) | 39 | 23,213 | 674,979,370 |
| Greek NT (Direct English) | 27 | 7,939 | 199,533,251 |
| Total | 66 | 31,152 | 874,512,621 |

The recorded voice is Darethehair's own, generated using PocketTTS and shared with his explicit permission for noncommercial Scripture listening and offline downloading/import in DirectBible. The release contains only generated verse audio; no original voice sample, cloned-voice profile, model weights, or generation database is published. This permission does not extend to voice cloning or unrelated uses. No LXX or Great Isaiah Scroll prerecorded packs are included.

## Listening and offline use

In DirectBible v0.3.47 or later, open the desired MT or NT book and choose **Listen → Recorded book audio**. If a compatible book pack is already installed, the button selects it; press **Play**. Otherwise it opens the current book's download/import controls. Download the selected ZIP, import that ZIP in Recorded audio packs, then choose **Recorded book audio** and press **Play**. The button does not initiate speech synthesis or download an archive automatically. The app verifies the recordings against its own source text before using them. Installing the app alone does not download recordings. In v0.3.46, use **Listen → Recorded audio packs → Find book downloads** instead (NT: under Offline audio).

[Catalog (JSON)](catalog.json) lists each published book with its exact archive size, SHA-256, manifest SHA-256, witness and coverage. Archives are stored as GitHub Release assets, not as thousands of audio files in Git history.

## Verification and continuity

All 31,152 recordings were checked against the pinned DirectBible v0.3.44 source revision `66dedee21509cb8f75ecad10507065d0315ae325` (unchanged in v0.3.46). The seven NT verses that changed after the original reviewed NT recording corpus were re-rendered; other recordings were reused after validation. All 66 local archive SHA-256 values matched the corresponding uploaded release assets before publication.

Do not delete or rename this repository or its published release assets without migrating the DirectBible catalog. The older [DGTBible-Audio](https://github.com/darethehair/DGTBible-Audio) repository remains in service for legacy DGTBible users and DirectBible's existing legacy narration options. This new repository does not replace or alter the older recordings.

For source text and project information, see [DirectBible](https://github.com/darethehair/DirectBible).
