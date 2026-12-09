#!/usr/bin/env python3
"""Validate the shared app contract and explicit editorial review coverage.

This checks data integrity, not clinical suitability or demonstration technique.
No network or third-party Python dependencies are required.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys
import unicodedata
from urllib.parse import urlparse

BODY_PARTS = {'core', 'legs', 'glutes', 'ankles', 'hips', 'full_body', 'upper_body'}
GOALS = {'higher_pop', 'manuals', '360s', 'transition_skating', 'landing_stability',
         'push_power', 'board_control', 'injury_prevention'}
PHASES = {'Warm-up': 0, 'Main': 1, 'Cool-down': 2}
TYPES = {'mobility', 'strength', 'balance', 'stretch', 'power', 'conditioning'}
SAFE_NAME = re.compile(r'^[a-z0-9_]+$')
SHA256 = re.compile(r'^[a-f0-9]{64}$')
NON_MUSCLES = {'proprioceptors', 'cardiovascular system', 'thoracic spine',
               'achilles tendon', 'it band'}
REQUIRED_EXERCISE_STRINGS = ('move', 'description', 'detailed_description',
    'json_file', 'video_file', 'beginner', 'intermediate', 'advanced',
    'equipment', 'exercise_type', 'duration_per_rep', 'skateboarding_benefit')
SHARED_FIELDS = ('description', 'detailed_description', 'target_muscles',
    'equipment', 'exercise_type', 'duration_per_rep', 'skateboarding_benefit',
    'safety_notes', 'body_parts', 'source_ids')


def canonical_hash(value: object) -> str:
    encoded = json.dumps(value, ensure_ascii=False, sort_keys=True,
                         separators=(',', ':')).encode('utf-8')
    return hashlib.sha256(encoded).hexdigest()


def normalize_name(value: str) -> str:
    return ' '.join(unicodedata.normalize('NFC', value).split()).lower()


def validate_assets(manifest: object, referenced_paths: set[str],
                    tracked_blobs: dict[str, str] | None = None) -> list[str]:
    """A same-name video replacement must have a new explicit media review."""
    errors = []
    rows = manifest.get('videos') if isinstance(manifest, dict) else None
    if not isinstance(rows, list):
        return ['video manifest: missing videos array']
    indexed = {}
    for row in rows:
        if not isinstance(row, dict) or not isinstance(row.get('path'), str):
            errors.append('video manifest: malformed entry')
            continue
        if row['path'] in indexed:
            errors.append('video manifest: duplicate path ' + row['path'])
        indexed[row['path']] = row
    for path in sorted(referenced_paths):
        row = indexed.get(path)
        if not row:
            errors.append(f'{path}: missing video manifest entry')
            continue
        digest = row.get('git_blob_sha')
        if not isinstance(digest, str) or not re.fullmatch(r'[a-f0-9]{40}', digest):
            errors.append(f'{path}: invalid reviewed Git blob SHA')
        if tracked_blobs is not None and tracked_blobs.get(path) != digest:
            errors.append(f'{path}: tracked video blob changed; inspect the new clip and update its review')
        media = row.get('media')
        if not isinstance(media, dict):
            errors.append(f'{path}: missing verified media metadata')
            continue
        media_sha = media.get('sha256')
        if not isinstance(media_sha, str) or not SHA256.fullmatch(media_sha):
            errors.append(f'{path}: invalid media SHA-256')
        for field in ('bytes', 'width', 'height', 'sampled_frames_reviewed'):
            if type(media.get(field)) is not int or media[field] <= 0:
                errors.append(f'{path}: invalid media {field}')
        if (isinstance(media_sha, str) and SHA256.fullmatch(media_sha)
                and type(media.get('bytes')) is int and media['bytes'] > 0):
            # All canonical videos are standard Git LFS objects. Bind the
            # downloaded media hash/size to the exact reviewed pointer blob.
            pointer = (f'version https://git-lfs.github.com/spec/v1\n'
                       f'oid sha256:{media_sha}\nsize {media["bytes"]}\n').encode()
            object_hash = hashlib.sha1(f'blob {len(pointer)}\0'.encode() + pointer).hexdigest()
            if object_hash != digest:
                errors.append(f'{path}: media hash/size do not match the reviewed LFS pointer')
        duration = media.get('duration_seconds')
        if (type(duration) not in (int, float) or not 0 < duration < 3600):
            errors.append(f'{path}: invalid media duration')
        if media.get('video_codec') != 'h264':
            errors.append(f'{path}: expected reviewed H.264 media')
        if not isinstance(media.get('review_scope'), str) or not media['review_scope'].strip():
            errors.append(f'{path}: missing visual review scope')
        url = media.get('source_url')
        if (not isinstance(url, str) or urlparse(url).scheme != 'https'
                or urlparse(url).netloc != 'media.githubusercontent.com'):
            errors.append(f'{path}: invalid verified media source URL')
    return errors


def validate(catalog: object, sources: object, review: object,
             asset_paths: set[str], catalog_bytes: bytes | None = None) -> list[str]:
    errors: list[str] = []

    def fail(where: str, message: str) -> None:
        errors.append(f'{where}: {message}')

    def text(value: object) -> bool:
        return isinstance(value, str) and bool(value.strip())

    def strings(value: object, where: str, allowed: set[str] | None = None,
                nonempty: bool = True) -> bool:
        if not isinstance(value, list) or (nonempty and not value):
            fail(where, 'must be a nonempty list' if nonempty else 'must be a list')
            return False
        if any(not text(item) for item in value):
            fail(where, 'all entries must be nonempty strings')
            return False
        if len(value) != len(set(value)):
            fail(where, 'contains duplicate entries')
        if allowed is not None and set(value) - allowed:
            fail(where, 'contains unknown values: ' + ', '.join(sorted(set(value) - allowed)))
        return True

    source_ids: set[str] = set()
    source_rows = sources.get('sources') if isinstance(sources, dict) else None
    if not isinstance(source_rows, list) or not source_rows:
        fail('sources', 'must contain a nonempty sources array')
    else:
        for i, source in enumerate(source_rows):
            where = f'sources[{i}]'
            if not isinstance(source, dict):
                fail(where, 'must be an object')
                continue
            for field in ('id', 'title', 'url', 'supports'):
                if not text(source.get(field)):
                    fail(where + '.' + field, 'must be a nonempty string')
            sid = source.get('id')
            if text(sid):
                if sid in source_ids:
                    fail(where, 'duplicate source ID')
                source_ids.add(sid)
            url = source.get('url')
            if text(url) and (urlparse(url).scheme != 'https' or not urlparse(url).netloc):
                fail(where + '.url', 'must be an absolute HTTPS URL')

    def refs(value: object, where: str) -> None:
        if strings(value, where):
            missing = set(value) - source_ids
            if missing:
                fail(where, 'unresolved sources: ' + ', '.join(sorted(missing)))

    if not isinstance(catalog, list) or not catalog:
        return errors + ['catalog: expected a nonempty top-level array']

    reviewed: dict[tuple[str, int, str], dict] = {}
    review_rows = review.get('entries') if isinstance(review, dict) else None
    if not isinstance(review_rows, list):
        fail('review', 'must contain an entries array')
    else:
        for index, row in enumerate(review_rows):
            where = f'review[{index}]'
            if not isinstance(row, dict):
                fail(where, 'must be an object')
                continue
            if (not text(row.get('workout')) or type(row.get('number')) is not int
                    or row['number'] <= 0 or not text(row.get('video_file'))):
                fail(where, 'invalid workout/number/video_file identity')
                continue
            key = (row['workout'], row['number'], row['video_file'])
            if key in reviewed:
                fail(where, 'duplicate review identity')
            reviewed[key] = row
            for field in ('changes', 'media_review'):
                if not text(row.get(field)):
                    fail(where + '.' + field, 'missing review rationale or media review scope')
            digest = row.get('reviewed_content_sha256')
            if not isinstance(digest, str) or not SHA256.fullmatch(digest):
                fail(where, 'invalid reviewed content SHA-256')
    if catalog_bytes is not None:
        expected = review.get('catalog_sha256') if isinstance(review, dict) else None
        if expected != hashlib.sha256(catalog_bytes).hexdigest():
            fail('review', 'catalog SHA-256 does not match the reviewed file')

    names: set[str] = set()
    revisions: set[int] = set()
    actual_review_keys: set[tuple[str, int, str]] = set()
    shared_videos: dict[str, tuple[str, dict]] = {}
    for wi, workout in enumerate(catalog):
        loc = f'workout[{wi}]'
        if not isinstance(workout, dict):
            fail(loc, 'must be an object')
            continue
        name = workout.get('name')
        if not text(name):
            fail(loc + '.name', 'must be a nonempty string')
            name = f'<invalid-{wi}>'
        normalized = normalize_name(name)
        if normalized in names:
            fail(loc, 'duplicate normalized workout name')
        names.add(normalized)
        loc = f'workout {name!r}'
        for field in ('icon', 'color', 'description'):
            if not text(workout.get(field)):
                fail(loc + '.' + field, 'must be a nonempty string')
        revision = workout.get('content_revision', 0)
        if type(revision) is not int or revision < 0:
            fail(loc + '.content_revision', 'must be a nonnegative integer; legacy absence means 0')
        else:
            revisions.add(revision)
        strings(workout.get('guidance'), loc + '.guidance')
        strings(workout.get('safety_notes'), loc + '.safety_notes')
        strings(workout.get('body_parts'), loc + '.body_parts', BODY_PARTS)
        strings(workout.get('training_goals'), loc + '.training_goals', GOALS)
        refs(workout.get('source_ids'), loc + '.source_ids')
        exercises = workout.get('exercises')
        if not isinstance(exercises, list) or not exercises:
            fail(loc + '.exercises', 'must be a nonempty array')
            continue
        exercise_names: set[str] = set()
        last_phase = -1
        for ei, exercise in enumerate(exercises, 1):
            loc_e = loc + f'.exercise[{ei}]'
            if not isinstance(exercise, dict):
                fail(loc_e, 'must be an object')
                continue
            for field in REQUIRED_EXERCISE_STRINGS:
                if not text(exercise.get(field)):
                    fail(loc_e + '.' + field, 'must be a nonempty string')
            move = exercise.get('move')
            if text(move):
                n = normalize_name(move)
                if n in exercise_names:
                    fail(loc_e, 'duplicate exercise name within workout')
                exercise_names.add(n)
            phase = exercise.get('section')
            if not isinstance(phase, str) or phase not in PHASES:
                fail(loc_e + '.section', 'expected Warm-up, Main, or Cool-down')
            elif PHASES[phase] < last_phase:
                fail(loc_e + '.section', 'phases must progress Warm-up, Main, Cool-down')
            else:
                last_phase = PHASES[phase]
            kind = exercise.get('exercise_type')
            if not isinstance(kind, str) or kind not in TYPES:
                fail(loc_e + '.exercise_type', 'unknown authored exercise category')
            if strings(exercise.get('target_muscles'), loc_e + '.target_muscles'):
                wrong = {x.lower() for x in exercise['target_muscles']} & NON_MUSCLES
                if wrong:
                    fail(loc_e + '.target_muscles', 'contains non-muscle labels: ' + ', '.join(sorted(wrong)))
            strings(exercise.get('safety_notes'), loc_e + '.safety_notes')
            strings(exercise.get('body_parts'), loc_e + '.body_parts', BODY_PARTS)
            refs(exercise.get('source_ids'), loc_e + '.source_ids')
            filename = exercise.get('video_file')
            if not isinstance(filename, str) or not SAFE_NAME.fullmatch(filename):
                fail(loc_e + '.video_file', 'expected a lowercase ASCII basename with underscores, no path or extension')
                continue
            if f'videos/{filename}.mp4' not in asset_paths:
                fail(loc_e + '.video_file', 'referenced video is not in the tracked asset inventory')
            if exercise.get('json_file') != filename + '.json':
                fail(loc_e + '.json_file', 'legacy JSON identifier must match the video basename')
            shared = {field: exercise.get(field) for field in SHARED_FIELDS}
            if filename in shared_videos:
                prior_loc, prior = shared_videos[filename]
                if shared != prior:
                    fail(loc_e, f'shared video metadata differs from {prior_loc}')
            else:
                shared_videos[filename] = (loc_e, shared)
            key = (name, ei, filename)
            actual_review_keys.add(key)
            row = reviewed.get(key)
            if row is None:
                fail(loc_e, 'missing editorial review entry')
            else:
                if row.get('exercise') != move or row.get('section') != phase:
                    fail(loc_e, 'review name or phase does not match')
                if row.get('source_ids') != exercise.get('source_ids'):
                    fail(loc_e, 'review sources do not match')
                if row.get('reviewed_content_sha256') != canonical_hash(exercise):
                    fail(loc_e, 'content changed after the recorded review')
    if len(revisions) != 1:
        fail('catalog', 'all workouts must have one consistent content_revision')
    for key in reviewed.keys() - actual_review_keys:
        fail('review', f'orphaned entry {key}')
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument('--asset-manifest', type=Path,
                        help='Explicit text-only snapshot mode; does not check live Git inventory')
    args = parser.parse_args()
    root = args.root.resolve()
    try:
        raw = (root / 'workouts.json').read_bytes()
        catalog = json.loads(raw)
        sources = json.loads((root / 'catalog/sources.json').read_text())
        review = json.loads((root / 'catalog/content-review.json').read_text())
        manifest = json.loads((root / 'catalog/video-manifest.json').read_text())
        tracked_blobs = None
        if args.asset_manifest:
            manifest_path = args.asset_manifest
            if not manifest_path.is_absolute():
                manifest_path = root / manifest_path
            manifest = json.loads(manifest_path.read_text())
            asset_paths = {entry['path'] for entry in manifest['videos']}
            mode = 'recorded asset snapshot'
        else:
            result = subprocess.run(['git', 'ls-files', '-s', '-z', '--', 'videos/*.mp4'], cwd=root,
                                    check=True, capture_output=True, text=True)
            tracked_blobs = {}
            for line in result.stdout.split('\0'):
                if line:
                    metadata, path = line.split('\t', 1)
                    _, sha, stage = metadata.split()
                    if stage != '0':
                        raise ValueError(f'Unmerged video index entry: {path}')
                    tracked_blobs[path] = sha
            asset_paths = set(tracked_blobs)
            mode = 'tracked Git asset inventory'
            if not asset_paths:
                raise ValueError('No tracked videos found. Use a complete checkout, or explicitly pass --asset-manifest for a text-only snapshot.')
        errors = validate(catalog, sources, review, asset_paths, raw)
        if isinstance(catalog, list):
            referenced = {f'videos/{e["video_file"]}.mp4' for w in catalog if isinstance(w, dict)
                          for e in w.get('exercises', []) if isinstance(e, dict)
                          and isinstance(e.get('video_file'), str)}
            errors.extend(validate_assets(manifest, referenced, tracked_blobs))
    except (OSError, ValueError, KeyError, TypeError, subprocess.CalledProcessError) as error:
        print(f'Validation could not run: {error}', file=sys.stderr)
        return 2
    if errors:
        print('\n'.join(errors), file=sys.stderr)
        return 1
    entries = [e for w in catalog for e in w['exercises']]
    print(f'Validated {len(catalog)} workouts, {len(entries)} entries, '
          f'{len({e["video_file"] for e in entries})} videos using {mode}; '
          f'revision {catalog[0].get("content_revision", 0)}.')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
