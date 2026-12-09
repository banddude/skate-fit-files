# SkateFit content review

**Reviewed:** December 8, 2026. **Catalog revision:** 1. **Scope:** all 7 workouts, all 63 exercise entries, and all 54 distinct referenced demonstration clips.

## What was verified

The active JSON array was reviewed entry by entry for movement descriptions, anatomy, equipment, difficulty instructions, phase labels, exercise type, tempo text, and claimed skating benefits. Each repeated video now uses one consistent movement description, equipment definition, muscle list, and safety guidance. All 54 referenced media objects were fetched successfully and parsed as H.264 MP4 files during this review. Four frames spaced across each clip were inspected to compare the visible movement and equipment with its text. This found several substantial description errors that a filename-only check could not catch.

The catalog remains backward-compatible: workout names and existing video/json filenames have not changed. Corrected content is shared by the native iOS app and Flutter Android app. The new optional metadata is described in the README. Both app bundles must contain the exact same reviewed `workouts.json` bytes.

## Material corrections

- Replaced invented anatomy labels such as proprioceptors, cardiovascular system, thoracic spine, Achilles tendon, and IT band in muscle lists. Muscle lists describe relevant primary movers or stabilizers, not a clinical assessment.
- Removed guaranteed sprain prevention, pain treatment, exact ollie replication, and automatic transfer to tricks. Training-goal tags are browsing topics, not measured effects. The historical `injury_prevention` tag is retained for compatibility and displayed by updated clients as Movement Preparation.
- Replaced locked-knee, forced-range, maximum-distance, all-out fatigue, and mandatory heavy-weight language. Instructions offer supported or non-jumping entry options and explain that video demonstrations can show harder variations.
- Removed fixed dumbbell weights chosen only from Beginner/Intermediate/Advanced labels, unsafe automatic step-height escalation, and the false idea that a heavier ball makes an isometric knee squeeze harder.
- Reduced jump and warm-up volumes and made jump drills optional selections. A pre-skate warm-up should prepare the user without prescribing an exhausting circuit. Pop Power no longer labels lateral jumping as a warm-up. All Pre-Skate Warm-Up rows are correctly labeled Warm-up.
- Retained historic workout names to protect saved workout references. Full Body Workout is explicitly described as lower-body and trunk focused; it does not claim to cover every major muscle group. No catalog duration or calorie totals are invented from exercise counts.

## How to interpret the recommendations

The suggested repetitions and holds are editor-authored starting options for general adult fitness. They are not a trial-validated skateboard-specific program or a prescription for an individual. The sources below informed the broad technique, anatomy, progression, and rest principles. No source should be read as endorsing SkateFit, every compound exercise variation, or the exact combination of sets in this catalog. Actual session length varies with the selected drills, experience, rests, pace, and equipment setup.

For unfamiliar loaded, single-leg, or jumping exercises, a qualified trainer can assess movement and progression in person. People with an injury, symptoms, or a condition that affects exercise need individualized advice. This review does not diagnose restrictions, certify every video frame, establish suitability for children or rehabilitation, or guarantee freedom from injury. Instructions telling the user to keep their head supported, use less depth, or take a simpler variation deliberately take priority over a harder demonstration.

## Media discrepancies corrected

| Video | Corrected observation |
|---|---|
| `banded_side_jumps` | The band is a flat floor marker, not resistance worn around the ankles. |
| `banded_abductors_with_kickouts` | Supine bridge with band above the knees and alternating knee extension. |
| `balanced_rdl_pass_through` | Hinge, rise, and weight pass beneath the raised knee. |
| `knee_hug_turns` | Supine knee-hug and hip-turn movement, not a standing pivot. |
| `kneeling_ins_and_outs` | Half-kneeling forward lunge and hamstring rock-back, not lateral abduction. |
| `weighted_crab_walks` | Upright lateral goblet-squat steps, not reverse-tabletop crawling. |
| `weighted_side_to_side_abductors` | Lateral lunge/weight shift with a medicine ball, not standing leg raises with dumbbells. |
| `kettle_bell_swings` | Two-handed dumbbell swing despite the historic title. Equipment and grip guidance explain the difference. |
| `squat_hold_and_pulses` | Ball-held squat includes a forward reach; equipment is optional in the starting variant. |
| `single_leg_board_stance` | Floor balance, with no board under the working foot. |
| `squat_calf_raise_hold` | Squat followed by standing heel raise, not a prolonged tiptoe squat. |
| `adductors_with_med_ball` | Supine squeeze includes a bridge variation. |
| `calf_and_ankle_stretch` | Standing split-stance, bent-knee calf stretch. |
| `calf_wall_stretch` | Front toes against the wall with heel grounded, not the separate rear-leg wall-stretch variant. |
| `straight_leg_hamstring_hug` | Seated leg movement, unlike the separate supine `straight_leg_hugs` video. |

## Entry-by-entry record

Every row below was reviewed and corrected. Source IDs resolve in the table after the records and in `catalog/sources.json`. Repeated clips are listed under each workout so coverage is explicit.

### Full Body Workout

| # | Exercise | Corrections / reasoning | Sources |
|---:|---|---|---|
| 1 | Lay-back knee hugs | Corrected knee-to-chest target from hip-flexor/core activation to posterior hip stretch; removed lifted-head and forced straight-leg requirements. | hip-conditioning, safe-exercise |
| 2 | Straight-leg hugs | Removed locked-knee cue, calf/back strengthening claim, and mandatory foot flexion. | hip-conditioning, safe-exercise |
| 3 | Glute bridges | Replaced garbled posterior-chain wording and guaranteed ollie power with a specific hip-extension description. | exercise-library, safe-exercise |
| 4 | Banded glute-bridge abductors | Unified instructions across two references to the same video; removed unsupported injury-prevention and direct board-control promises. | hip-conditioning, exercise-library |
| 5 | Ankle circles | Removed forced end-range, joint decompression, lymphatic-drainage, and injury-risk claims; same technique in all three workouts. | ankle-conditioning, safe-exercise |
| 6 | Banded ankle flicks | Reclassified resistance work as strength; removed false intrinsic-muscle anatomy and guaranteed sprain prevention. | ankle-conditioning, safe-exercise |
| 7 | Banded knee drives | Removed anatomical term ankle balance sensors and exact ollie-power claims; replaced mandatory heavier-band progression. | exercise-library, resistance-2026 |
| 8 | Lateral banded walk | Unified shared-video technique; replaced knee-injury guarantees with observable alignment cues and moderate preparation volume. | hip-conditioning, resistance-2026 |
| 9 | Balanced RDL pass-through | Video correction: the dumbbell transfer occurs beneath the raised knee as the skater returns upright, not under the rear leg at the bottom of the hinge. Removed fixed loads. | exercise-library, balance-basics, resistance-2026 |
| 10 | Banded side leg raise | Removed unsupported population-specific hip weakness and knee injury claims. | hip-conditioning, safe-exercise |
| 11 | Weighted single-leg balance hold | Corrected false centre-of-gravity mechanism, eliminated fixed-weight prescription and fall-prevention guarantee. | balance-basics, resistance-2026 |
| 12 | Straight-leg hamstring hug | Video correction from 16 sampled frames: seated thigh-supported knee extension/hamstring stretch, not supine or a forward reach to the foot. Removed locked-knee cues. | hip-conditioning, safe-exercise |
| 13 | Calf wall stretch | Removed Achilles-as-muscle label, forceful stretch cue, and guaranteed push-off/recovery benefits. | ankle-conditioning, safe-exercise |
| 14 | Figure-four stretch | Corrected hip-flexor/IT-band target claims and removed claimed treatment of hip dysfunction or back pain. | hip-conditioning, safe-exercise |
| 15 | Standing crossed-leg hamstring | Removed incorrect front-leg isolation assertion, unsupported calf/back targets and direct board-control claims. | hip-conditioning, safe-exercise |

### Pop Power

| # | Exercise | Corrections / reasoning | Sources |
|---:|---|---|---|
| 1 | Squat + calf raise hold | Video correction: squat followed by standing heel raise, not a prolonged tiptoe hold in a deep squat. Removed exact pop-mechanics claim and inconsistent hold metadata. | exercise-library, balance-basics |
| 2 | Banded side jumps | Video correction: band is a floor marker, not resistance around the ankles; removed tripping-prone band placement and reduced jumping volume. | plyometric-principles, lateral-jump, safe-exercise |
| 3 | Isolated foot banded hi-knee pop-ups | Removed exact ollie-activation claims and prescribed high-volume explosive progression. | plyometric-principles, resistance-2026 |
| 4 | Jump squats | Reduced fatigue-oriented 12–20-rep jump sets, removed maximum-height demand and guaranteed trick gains. | plyometric-principles, resistance-2026, lateral-jump |
| 5 | Banded crab squat leaps | Corrected impossible constant-depth jumping cue, reduced cumulative jump volume, removed carving-mechanics promises. | plyometric-principles, lateral-jump |
| 6 | Single foot explosive calf raises | Removed universal explosive-speed prescription and claimed precise ollie-initiation mechanism. | ankle-conditioning, resistance-2026 |
| 7 | Weighted step ups | Unified shared-video guide; removed fixed 15–30-pound loads and automatic at/above-knee-height progression; corrected descent sequence. | step-up, resistance-2026 |
| 8 | Alternating step ups with high knees | Removed cardiovascular-system muscle label, exact explosive-duration claim, and instruction to preserve power under fatigue. | step-up, safe-exercise |
| 9 | Isometric single foot squat holds | Video shows weighted deep single-leg squat; prescription clearly starts with supported shallow holds and removes ambiguous pounds of assistance. | exercise-library, balance-basics, resistance-2026 |
| 10 | Mountain climber plank hold with leg kickbacks | Clarified combined knee-drive/kickback pattern and removed absolute form/performance assertions and high-volume prescription. | exercise-library, safe-exercise |
| 11 | Mountain climber burnout | Removed all-out/maximal-fatigue demand, cardiovascular-system muscle label, and mental-toughness claims. | safe-exercise, resistance-2026 |

### Mobility & Activation

| # | Exercise | Corrections / reasoning | Sources |
|---:|---|---|---|
| 1 | Kneeling ins and outs | Video correction: half-kneeling lunge to hamstring rock-back, not lateral kneeling/abduction. Corrected primary mobility targets. | hip-conditioning, safe-exercise |
| 2 | Knee hug turns | Video correction: supine knee-hug/hip-turn sequence, not a standing step-and-turn. Removed thoracic-spine muscle label and trick-transfer claims. | hip-conditioning, balance-basics |
| 3 | Heel floor bridges | Corrected forced calf/plantar-fascia stretch and explosive-ollie claims. | exercise-library, safe-exercise |
| 4 | Pigeon bridges | Reclassified loaded bridging as strength; removed hip-flexor stretch and guaranteed imbalance-correction claims. | exercise-library, hip-conditioning |
| 5 | Banded Glute Bridge Abductors | Unified instructions across two references to the same video; removed unsupported injury-prevention and direct board-control promises. | hip-conditioning, exercise-library |
| 6 | Banded abductors with kickouts | Video correction: supine banded bridge with alternating knee extension, not the previous standing abduction/ankle-flick description. | hip-conditioning, safe-exercise |
| 7 | 1 foot heel bridges | Removed unsupported calf mobility and hip-flexor flexibility claims; reduced preparation volume. | exercise-library, safe-exercise |

### Strength

| # | Exercise | Corrections / reasoning | Sources |
|---:|---|---|---|
| 1 | Thrusters | Removed mandatory deep squat, heel-only drive, heavier-is-advanced assumption, and direct ollie-power promise. | exercise-library, resistance-2026 |
| 2 | Squat hold and pulses | Video correction: ball-held squat with forward arm reach, not only an unweighted squat pulse. Added optional equipment and removed fatigue-oriented max-depth instructions. | exercise-library, resistance-2026 |
| 3 | Weighted Crab Walks | Video correction: upright lateral goblet-squat walk with one dumbbell, not reverse-tabletop walking while holding dumbbells. Corrected equipment and muscle targets. | exercise-library, safe-exercise |
| 4 | Weighted Lunges | Removed rigid knee-over-ankle/90-degree requirements and guaranteed skating transfer. | exercise-library, resistance-2026 |
| 5 | Weighted step ups | Unified shared-video guide; removed fixed 15–30-pound loads and automatic at/above-knee-height progression; corrected descent sequence. | step-up, resistance-2026 |
| 6 | Weighted side 2 side abductors | Video correction: wide-stance lateral lunge with a medicine ball, not standing hip-abduction/stepping with dumbbells. Corrected equipment and primary muscles. | hip-conditioning, resistance-2026 |
| 7 | 1 foot balance weight press | Removed fixed 5–20-pound progression and complex-trick guarantees; corrected primary press muscles. | balance-basics, exercise-library, resistance-2026 |
| 8 | Kettle Bell swings | Video correction: actual demonstration uses a dumbbell despite kettlebell name. Added equipment/grip clarification and skill-based progression; removed high-volume heavy swing demand. | kettlebell-basics, resistance-2026 |

### Core & Stability

| # | Exercise | Corrections / reasoning | Sources |
|---:|---|---|---|
| 1 | Side plank dips | Removed contradictory straight-line-through-dip cue, duplicate words, and lower-back injury-prevention guarantee. | exercise-library, safe-exercise |
| 2 | Banded mountain climbers | Removed cardiovascular-system muscle entry, one-second speed demand, and direct kickflip/ollie promises. | exercise-library, resistance-2026 |
| 3 | Banded Side clams | Removed false guaranteed isolation/compensation elimination and knee-protection claim. | hip-conditioning, resistance-2026 |
| 4 | Adductors with med ball | Video correction: supine ball squeeze with a bridge variation. Removed heavier-ball progression and unsupported knee alignment promises. | hip-conditioning, resistance-2026 |
| 5 | Sitting bench pigeon and knee hugs | Clarified two-position duration and removed hip-flexor stretch/guaranteed recovery assertions. | hip-conditioning, safe-exercise |

### Pre-Skate Warm-Up

| # | Exercise | Corrections / reasoning | Sources |
|---:|---|---|---|
| 1 | Ankle circles | Removed forced end-range, joint decompression, lymphatic-drainage, and injury-risk claims; same technique in all three workouts. | ankle-conditioning, safe-exercise |
| 2 | Ankle rocks | Removed maximal-range requirement and guaranteed board-control effects. | ankle-conditioning, balance-basics |
| 3 | Standing weight shifts | Removed proprioceptors-as-muscles entry and guaranteed fall prevention. | balance-basics, safe-exercise |
| 4 | Knee hug turns | Video correction: supine knee-hug/hip-turn sequence, not a standing step-and-turn. Removed thoracic-spine muscle label and trick-transfer claims. | hip-conditioning, balance-basics |
| 5 | Single leg board stance | Video correction: floor-based single-leg balance, not balance-board training. Removed unnecessary board equipment, unsafe beginner instability, and exact transfer claims. | balance-basics, safe-exercise |
| 6 | Ice skaters | Corrected false pumping analogy and reduced jump volume/intensity for a pre-skate warm-up. | plyometric-principles, lateral-jump |
| 7 | Single leg bounds | Video correction from 16 sampled frames: traveling high-knee bounds with walking resets, not a prescription for repeated maximal same-leg hops. Beginner option is marching. | plyometric-principles, lateral-jump |
| 8 | Lateral banded walk | Unified shared-video technique; replaced knee-injury guarantees with observable alignment cues and moderate preparation volume. | hip-conditioning, resistance-2026 |
| 9 | Calf raises | Reduced pre-skate fatigue volume and removed guaranteed impact absorption/push-off improvements. | ankle-conditioning, safe-exercise |
| 10 | Balance board tilts | Removed proprioceptors muscle label, guaranteed reaction-time/fall-risk effects and automatic skate-transfer assertion. | balance-basics, safe-exercise |

### Post-Skate Cool-Down

| # | Exercise | Corrections / reasoning | Sources |
|---:|---|---|---|
| 1 | Calf wall stretch | Removed Achilles-as-muscle label, forceful stretch cue, and guaranteed push-off/recovery benefits. | ankle-conditioning, safe-exercise |
| 2 | Calf and ankle stretch | Video correction: standing split-stance bent-knee calf stretch, not interchangeable seated or foot-elevated positions. Removed cramp and tendon-treatment claims. | ankle-conditioning, safe-exercise |
| 3 | Hip flexor stretch | Removed unsupported core target, strong stretch demand, and guaranteed prevention of back pain or compensation. | hip-conditioning, safe-exercise |
| 4 | Standing crossed-leg hamstring | Removed incorrect front-leg isolation assertion, unsupported calf/back targets and direct board-control claims. | hip-conditioning, safe-exercise |
| 5 | Flamingo stretch | Removed broad hip-flexor target and guaranteed knee-pain/performance benefits; made support explicit. | knee-conditioning, safe-exercise |
| 6 | Figure-four stretch | Corrected hip-flexor/IT-band target claims and removed claimed treatment of hip dysfunction or back pain. | hip-conditioning, safe-exercise |
| 7 | Ankle circles | Removed forced end-range, joint decompression, lymphatic-drainage, and injury-risk claims; same technique in all three workouts. | ankle-conditioning, safe-exercise |

## Sources and what they support

All URLs were retrieved during this review. Content is paraphrased in original wording; these are references, not endorsements.

| ID | Source | Scope used |
|---|---|---|
| `safe-exercise` | [MedlinePlus: How to avoid exercise injuries](https://medlineplus.gov/ency/patientinstructions/000859.htm) | Warm-up, gradual progression, rest, comfortable stretching, and stopping for pain. Does not establish the efficacy of this SkateFit routine. |
| `resistance-2026` | [ACSM 2026 resistance training position stand](https://doi.org/10.1249/MSS.0000000000003897) | General resistance-training evidence for healthy adults, individualization, and lower-volume power work; not validation of specific skateboard tricks. |
| `resistance-summary` | [ACSM: Updated resistance training guidelines](https://acsm.org/resistance-training-guidelines-update-2026/) | Public summary of the 2026 position stand: appropriate, sustainable training rather than complexity or mandatory failure. |
| `hip-conditioning` | [AAOS: Hip conditioning program](https://www.orthoinfo.org/bodypart/hip-thigh/hip-conditioning-program/) | Reference anatomy for hamstring, posterior hip, abductor/adductor and clamshell movements; rehabilitation program is not transplanted as a universal prescription. |
| `ankle-conditioning` | [AAOS: Foot and ankle conditioning program](https://www.orthoinfo.org/bodypart/foot-ankle/foot-and-ankle-conditioning-program/) | Reference ankle range-of-motion, resistance and calf exercise mechanics; no individual sprain-prevention guarantee. |
| `knee-conditioning` | [AAOS: Knee conditioning program](https://www.orthoinfo.org/bodypart/kneelower-leg/knee-conditioning-program/) | Quadriceps, hamstring and calf anatomy and gentle stretching principles. |
| `exercise-library` | [NASM: Exercise library](https://www.nasm.org/resource-center/exercise-library) | General movement patterns and primary muscle groups for bridges, hinges, squats, lunges, planks and presses. Compound variants are described from the actual repository clips. |
| `balance-basics` | [NHS: Balance exercises](https://www.nhs.uk/live-well/exercise/balance-exercises/) | Gradual balance practice on a stable surface with wall or chair support available. |
| `plyometric-principles` | [NSCA: Basics of strength and conditioning manual](https://www.nsca.com/contentassets/116c55d64e1343d2b264e05aaf158a91/basics_of_strength_and_conditioning_manual.pdf) | Chapter on special training methods: preparation, low-intensity entry, progressive loading and attention to landing surfaces and skill. |
| `lateral-jump` | [ACE: Lateral cone jumps](https://www.acefitness.org/resources/everyone/exercise-library/120/lateral-cone-jumps/) | Landing mechanics and need to learn basic squatting/jumping before lateral jumping. SkateFit uses smaller entry options and no elevated obstacles. |
| `step-up` | [ACE: Step-up](https://www.acefitness.org/resources/everyone/exercise-library/28/step-up/) | Stable platform, foot placement and controlled step mechanics; no universal high-box or fixed-weight requirement. |
| `kettlebell-basics` | [ACE: How to get started with kettlebells](https://www.acefitness.org/resources/pros/expert-articles/5269/how-to-get-started-with-kettlebells/) | Learn deadlift/hinge skills before swinging; movement quality and controlled hip drive. |
| `balanced-strength` | [NHS: How to improve strength and flexibility](https://www.nhs.uk/live-well/exercise/how-to-improve-strength-flexibility/) | Strength work should cover the major muscle groups over a program; no universal duration for strength and flexibility sessions. |
| `rest-context` | [ACSM 2002 progression position stand (historical rest guidance)](https://pubmed.ncbi.nlm.nih.gov/11828249/) | Context for the optional 1–2 minute strength and 2–3 minute power rest starting points. Superseded for overall programming by the 2026 position stand; rest still depends on effort and readiness. |

## Future edits and validation

Run `python3 scripts/validate_content.py` in a normal Git checkout. The validator reads tracked `videos/*.mp4` paths without downloading LFS objects and checks the catalog, source IDs, metadata types, consistent revision numbers, phase ordering, stable review coverage, shared-video consistency, and safe filenames. It also compares each referenced tracked Git LFS pointer SHA with the reviewed manifest and binds that pointer to the fetched media SHA-256 and byte count. Replacing a clip under the same filename fails until the new media has an updated review. It verifies an editorial review record for every exercise entry. The 24 unit tests mutate valid fixtures to ensure the validator rejects missing assets, invalid revisions, malformed fields, unsupported anatomical labels, broken source references, and inconsistent shared clips.

Increment `content_revision` on **every** workout whenever publishing content corrections. The clients prefer a higher-revision bundled catalog over an older cached copy and reject a lower-revision network response. Changing a workout name or introducing an explicit `id` requires an app-side library migration; do not casually rename identities. Update the review row, inspect the referenced media, and keep both app bundles synchronized before release.

Automation checks structure and previously identified error classes; it cannot judge whether a new exercise is medically suitable or whether a video demonstrates good technique. A changed or new clip needs another visual review.
