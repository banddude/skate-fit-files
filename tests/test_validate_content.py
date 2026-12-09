import copy
import importlib.util
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('validate_content', ROOT / 'scripts/validate_content.py')
validator = importlib.util.module_from_spec(spec)
spec.loader.exec_module(validator)


class CatalogValidationTests(unittest.TestCase):
    def setUp(self):
        self.catalog = json.loads((ROOT / 'workouts.json').read_text())
        self.sources = json.loads((ROOT / 'catalog/sources.json').read_text())
        self.review = json.loads((ROOT / 'catalog/content-review.json').read_text())
        manifest = json.loads((ROOT / 'catalog/video-manifest.json').read_text())
        self.manifest = manifest
        self.assets = {x['path'] for x in manifest['videos']}

    def errors(self):
        return validator.validate(self.catalog, self.sources, self.review, self.assets)

    def assertError(self, text):
        self.assertTrue(any(text in e for e in self.errors()), self.errors())

    def test_complete_reviewed_catalog(self):
        self.assertEqual([], self.errors())
        self.assertEqual([], validator.validate(self.catalog, self.sources, self.review,
                                               self.assets, (ROOT / 'workouts.json').read_bytes()))

    def test_missing_video(self):
        self.assets.remove('videos/ankle_circles.mp4')
        self.assertError('not in the tracked asset inventory')

    def test_path_traversal_rejected(self):
        self.catalog[0]['exercises'][0]['video_file'] = '../ankle_circles'
        self.assertError('ASCII basename')

    def test_wrong_top_level_shape_rejected(self):
        self.catalog = {'workouts': self.catalog}
        self.assertError('top-level array')

    def test_duplicate_normalized_workout_name_rejected(self):
        self.catalog[1]['name'] = '  FULL  BODY WORKOUT  '
        self.assertError('duplicate normalized workout name')

    def test_invalid_revision_types_and_values(self):
        for value in (True, -1, 1.5, '1', None):
            with self.subTest(value=value):
                self.catalog[0]['content_revision'] = value
                self.assertError('nonnegative integer')

    def test_inconsistent_revision_rejected(self):
        self.catalog[0]['content_revision'] = 2
        self.assertError('consistent content_revision')

    def test_legacy_absent_revisions_are_zero(self):
        for workout in self.catalog:
            workout.pop('content_revision')
        self.assertFalse(any('content_revision' in error for error in self.errors()))

    def test_unknown_source_rejected(self):
        self.catalog[0]['exercises'][0]['source_ids'].append('invented-citation')
        self.assertError('unresolved sources')

    def test_missing_safety_guidance_rejected(self):
        self.catalog[0]['safety_notes'] = []
        self.assertError('safety_notes: must be a nonempty list')

    def test_non_muscle_anatomy_rejected(self):
        self.catalog[0]['exercises'][0]['target_muscles'] = ['proprioceptors']
        self.assertError('non-muscle labels')

    def test_bad_phase_order_rejected(self):
        self.catalog[0]['exercises'][0]['section'] = 'Cool-down'
        self.assertError('phases must progress')

    def test_shared_video_cannot_drift(self):
        self.catalog[-1]['exercises'][-1]['equipment'] = 'dumbbells'
        self.assertError('shared video metadata differs')

    def test_changed_content_requires_review(self):
        self.catalog[0]['exercises'][0]['beginner'] = '100 reps'
        self.assertError('content changed after the recorded review')

    def test_missing_review_detected(self):
        self.review['entries'].pop(0)
        self.assertError('missing editorial review entry')

    def test_orphaned_review_detected(self):
        orphan = copy.deepcopy(self.review['entries'][0])
        orphan['number'] = 99
        self.review['entries'].append(orphan)
        self.assertError('orphaned entry')

    def test_whole_file_review_hash_checks_guidance(self):
        modified = copy.deepcopy(self.catalog)
        modified[0]['guidance'][0] = 'Different guidance'
        raw = json.dumps(modified).encode()
        errors = validator.validate(modified, self.sources, self.review, self.assets, raw)
        self.assertTrue(any('catalog SHA-256' in error for error in errors))

    def test_malformed_optional_fields_report_errors_without_crashing(self):
        self.catalog[0]['exercises'][0]['body_parts'] = [None]
        self.catalog[0]['training_goals'] = 'higher_pop'
        self.assertError('all entries must be nonempty strings')
        self.assertError('must be a nonempty list')

    def test_unknown_authoring_tag_caught(self):
        self.catalog[0]['body_parts'] = ['leggs']
        self.assertError('unknown values: leggs')

    def test_referenced_video_media_review_complete(self):
        paths = {f'videos/{e["video_file"]}.mp4' for w in self.catalog for e in w['exercises']}
        blobs = {x['path']: x['git_blob_sha'] for x in self.manifest['videos']}
        self.assertEqual([], validator.validate_assets(self.manifest, paths, blobs))

    def test_same_filename_new_pointer_requires_review(self):
        path = 'videos/ankle_circles.mp4'
        blobs = {x['path']: x['git_blob_sha'] for x in self.manifest['videos']}
        blobs[path] = 'a' * 40
        errors = validator.validate_assets(self.manifest, {path}, blobs)
        self.assertTrue(any('tracked video blob changed' in e for e in errors))

    def test_missing_media_review_rejected(self):
        entry = next(x for x in self.manifest['videos'] if x['path'] == 'videos/ankle_circles.mp4')
        entry.pop('media')
        errors = validator.validate_assets(self.manifest, {entry['path']})
        self.assertTrue(any('missing verified media metadata' in e for e in errors))

    def test_media_hash_is_bound_to_lfs_pointer(self):
        entry = next(x for x in self.manifest['videos'] if x['path'] == 'videos/ankle_circles.mp4')
        entry['media']['sha256'] = 'b' * 64
        errors = validator.validate_assets(self.manifest, {entry['path']})
        self.assertTrue(any('do not match the reviewed LFS pointer' in e for e in errors))

    def test_saved_workout_identity_compatibility(self):
        existing = {'Full Body Workout', 'Pop Power', 'Mobility & Activation', 'Strength',
                    'Core & Stability', 'Pre-Skate Warm-Up', 'Post-Skate Cool-Down'}
        current = {w['name'] for w in self.catalog}
        self.assertTrue(existing <= current, 'Renaming requires an explicit saved-library migration.')
        self.assertFalse(any(w.get('id') for w in self.catalog),
                         'Introducing IDs requires an explicit saved-library migration.')


if __name__ == '__main__':
    unittest.main()
