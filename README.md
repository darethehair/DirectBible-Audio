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

In DirectBible v0.3.49 or later, open **Listen**, choose **Darethehair · Recorded MT English · Stream** or **Darethehair · Recorded NT English · Stream**, and press Play. Recordings stream directly, verse by verse, from [DirectBible-Audio Pages](https://darethehair.github.io/DirectBible-Audio/). The app verifies current verse text and clip digests, reuses matching existing saved recordings, and can cache previously played verses. No manual ZIP download or import is necessary for ordinary playback. The 66 original ZIPs remain available for advanced offline import; direct whole-book offline saving is planned. Existing legacy streams remain separate. No silent voice or witness substitution is performed.

Audio Pages publishes the exact extracted contents of the 66 approved archives without committing 31,152 audio files to Git history. [Verified publication](https://github.com/darethehair/DirectBible-Audio/actions/runs/51205328320): 871,107,757 bytes of verified content; 31,152 clips; all archive, manifest and audio hashes checked. The Pages site and Release ZIPs have separate hosting limits. Do not disable Pages or delete the archived release without migrating DirectBible's streaming catalog.

[Catalog (JSON)](catalog.json) lists each published book with its exact archive size, SHA-256, manifest SHA-256, witness and coverage. Archives are stored as GitHub Release assets, not as thousands of audio files in Git history.

## Verification and continuity

All 31,152 recordings were checked against the pinned DirectBible v0.3.44 source revision `66dedee21509cb8f75ecad10507065d0315ae325` (unchanged in v0.3.46). The seven NT verses that changed after the original reviewed NT recording corpus were re-rendered; other recordings were reused after validation. All 66 local archive SHA-256 values matched the corresponding uploaded release assets before publication.

Do not delete or rename this repository or its published release assets without migrating the DirectBible catalog. The older [DGTBible-Audio](https://github.com/darethehair/DGTBible-Audio) repository remains in service for legacy DGTBible users and DirectBible's existing legacy narration options. This new repository does not replace or alter the older recordings.

For source text and project information, see [DirectBible](https://github.com/darethehair/DirectBible).


## Recorded English v2 correction overlay (prepared)

The original immutable 66 v1 ZIPs, catalog and streamed audio remain unchanged. Five replacement book ZIPs under `recorded-english-v2` replace exactly eight corrected English verse clips; all other recordings are identical. The new catalog pins the replacement archives, manifests and eight revised text/audio fingerprints. Pages retains v1 bytes and adds only five v2 manifests and eight replacement clips plus the versioned catalog. The new DirectBible reader uses the v2 pin while unchanged recordings retain their original cache URLs. The original public release remains valid for the old text. New manifests identify the reproducible exact Scripture source anchor `8a5aa1b8a51c8d492f7330153b2b7b35c87bed42`; NT source pin is the raw 260-chapter SHA manifest, MT is the exact staged native index SHA. The archive and v2 Pages deployment are not live until the owner authorizes and verifies them. All existing license and no-source-voice-profile conditions remain.
