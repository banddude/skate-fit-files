# SkateFit shared content

This repository is the shared workout and demonstration-video source for [SkateFit iOS](https://github.com/banddude/skatefit-ios) and [SkateFit Android](https://github.com/banddude/skatefit-android-prototype). The iOS app is native SwiftUI; the Android app is Flutter. Both consume the same catalog. This repository does not contain an account service, user analytics, personal workout records, or a health-data backend.

The current reviewed catalog has **7 workouts, 63 exercise entries, and 54 distinct referenced videos**. Review scope, corrected errors, sources, and remaining limits are recorded in [docs/content-audit.md](docs/content-audit.md). Existing files under `videos/` and `android_videos/` include unused or alternate clips; their mere presence does not mean that the apps use them.

## Files

| Path | Purpose |
|---|---|
| `workouts.json` | The canonical JSON array consumed by both apps |
| `onboarding.json` | Optional onboarding copy used by the iOS content service |
| `videos/` | Canonical MP4 demonstrations, stored using Git LFS |
| `android_videos/` | Older alternate encodings; current Android uses the canonical `videos/` paths |
| `catalog/sources.json` | Reference IDs, URLs, and the claims each source supports |
| `catalog/content-review.json` | Review coverage and content hashes for every exercise entry |
| `catalog/video-manifest.json` | Canonical-video paths, pointer hashes, and verified media hashes / metadata |
| `scripts/validate_content.py` | Catalog, metadata, asset-reference, and review-integrity validation |
| `tests/` | Validator regression tests |
| `docs/` | Public website, privacy pages, and content review documentation |

## Catalog contract

`workouts.json` is a **top-level array**, not an object containing `workouts` or `sections`. Exercises are ordered within each workout and each has a `section` string.

```json
[
  {
    "name": "Example Workout",
    "icon": "figure.run",
    "color": "blue",
    "content_revision": 1,
    "description": "A brief description of the actual training focus.",
    "guidance": ["How to select exercises, rest, and progress."],
    "safety_notes": ["Use a comfortable range and stop for pain."],
    "body_parts": ["legs", "hips"],
    "training_goals": ["board_control"],
    "source_ids": ["safe-exercise"],
    "exercises": [
      {
        "section": "Main",
        "move": "Example movement",
        "description": "A concise, concrete movement description.",
        "detailed_description": "Setup, movement, and control cues in plain language.",
        "json_file": "example_movement.json",
        "video_file": "example_movement",
        "beginner": "6 reps per side (1 set; easier variation allowed)",
        "intermediate": "8 reps per side (2 sets)",
        "advanced": "10 reps per side (2 sets)",
        "target_muscles": ["glutes", "quadriceps"],
        "equipment": "none",
        "exercise_type": "strength",
        "duration_per_rep": "Controlled movement and return",
        "skateboarding_benefit": "General conditioning context, without a promised trick outcome.",
        "safety_notes": ["Use a support if needed."],
        "body_parts": ["legs", "glutes"],
        "source_ids": ["exercise-library"]
      }
    ]
  }
]
```

This example documents field shape; `example_movement.mp4` is not an actual asset.

### Identity and compatibility

- Keep workout names stable. Both apps use normalized names as saved-library identities unless an explicit `id` is supplied. Renaming a workout or adding an `id` requires an app migration so favorites and playlists remain attached.
- `video_file` is a safe basename without `.mp4`. It maps to `videos/<video_file>.mp4`. Shared filenames deliberately share a single cache entry and a single reviewed movement description.
- `json_file` is a legacy identifier. Separate per-exercise JSON files are not required or fetched by the current apps.
- Optional `description`, `guidance`, `safety_notes`, `body_parts`, `training_goals`, `source_ids`, and `content_revision` extend the existing contract. Old app versions ignore fields they do not decode.
- `target_muscles` is an array of strings. `equipment` remains a string. Unknown optional metadata must not crash app decoding.
- Workout `body_parts` overrides derived exercise categories. Canonical values are `core`, `legs`, `glutes`, `ankles`, `hips`, `full_body`, and `upper_body`.
- Goal values remain `higher_pop`, `manuals`, `360s`, `transition_skating`, `landing_stability`, `push_power`, `board_control`, and `injury_prevention`. They organize browsing, not measured outcomes. Updated apps label the compatibility value `injury_prevention` as **Movement Preparation**.
- `duration_per_rep` is human-readable pace guidance, not a numeric timer. A hold, repetition, step, and entire set are different units. Neither this field nor an exercise count provides an accurate total workout duration. Actual session records use the app's active elapsed time, not this catalog.

### Content revision

Every workout carries the same nonnegative integer `content_revision`. An absent revision in a legacy catalog means `0`. This reviewed catalog is revision `1`.

Increment the revision on **all** workouts when publishing content corrections. Updated apps can then prefer a newer bundled catalog over an older cached copy during an offline upgrade, and reject a stale network response. A mixture of revision numbers in one file is invalid. Update both app bundles to the exact canonical file when releasing a content change.

## Content delivery and offline behavior

The apps fetch the catalog over HTTPS:

- [Workout JSON](https://raw.githubusercontent.com/banddude/skate-fit-files/main/workouts.json)
- [Onboarding JSON](https://raw.githubusercontent.com/banddude/skate-fit-files/main/onboarding.json)

Video bytes come from GitHub's LFS media endpoint:

```text
https://media.githubusercontent.com/media/banddude/skate-fit-files/main/videos/<video_file>.mp4
```

A raw Git URL may return a short LFS pointer instead of an MP4. Do not treat a successful HTTP status alone as proof that a playable video was downloaded. The clients validate and cache video content. Bundled catalog instructions are available offline; a video must already be downloaded to play offline. Downloads are subject to network, storage, and operating-system constraints.

The website under `docs/` is published separately using GitHub Pages. Public app availability, releases, and device support should be stated only when verified. Do not add invented launch dates, download counts, subscriptions, or analytics claims.

## Reviewing and changing content

1. Inspect the existing entry and the actual referenced video. A filename can describe the movement inaccurately.
2. Check anatomy, equipment, movement setup, progression, and claims against appropriate sources. Use concrete cues and distinguish a demonstrated variation from a simpler starting option.
3. Keep workout identities and video paths stable unless an explicit migration is part of the change.
4. Update `catalog/content-review.json`, including the edited entry's canonical JSON SHA-256 and the final catalog-file SHA-256. Source IDs must resolve in `catalog/sources.json`.
5. Increment the catalog revision consistently, run validation and tests, and review a pull request before merging.
6. Synchronize the reviewed file into both app bundles and run each app's decoder and UI regressions.

### Validation

Python 3's standard library is sufficient. In a normal repository checkout:

```sh
python3 scripts/validate_content.py
python3 -m unittest discover -s tests -v
```

No LFS media download is needed for CI reference validation: the validator checks tracked video paths and blob SHAs using `git ls-files -s`. It compares referenced pointer SHAs with the reviewed manifest and verifies that each pointer matches the recorded media hash and size. For an intentionally text-only audit checkout, the explicit snapshot mode can be used:

```sh
python3 scripts/validate_content.py --asset-manifest catalog/video-manifest.json
```

Snapshot mode verifies references against the recorded path inventory; it does not prove live media availability. The December 2026 review separately downloaded and inspected all 54 referenced clips. Future video changes require another media review.

## Editorial boundaries

The repetition and hold options are general adult-fitness starting suggestions, not an individual rehabilitation plan. Fitness improvements, skating skill, injury risk, and recovery vary. Sources informing broad guidance do not endorse SkateFit or prove that a given drill causes a specific trick improvement. Use the [full review](docs/content-audit.md) for evidence scope and limitations.

The title “Full Body Workout” is retained to preserve existing saved references, but its current exercises primarily cover hips, legs, ankles, and trunk control. Its description makes that focus clear. A balanced strength program also needs appropriate upper-body work.

Use [GitHub issues](https://github.com/banddude/skate-fit-files/issues) for content errors. Include the workout, exercise, and the statement or video segment that needs review.
