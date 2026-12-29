"""The public checkout contains games and their shared dependencies only."""
import sys
import shutil
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / 'scripts'), str(ROOT / 'ci_checks')]
import files_image
import task_conventions as tc


class LayoutTests(unittest.TestCase):
    def test_generated_task_text_uses_lf_before_digest(self):
        source = tc.task_dir('llm4cardgame-match-uno-i01-standard')
        with tempfile.TemporaryDirectory() as tmp:
            task = Path(tmp) / source.name
            shutil.copytree(source, task, ignore=shutil.ignore_patterns('__pycache__'))
            asset = task / 'environment/sim/byte-fixture.bin'
            payload = b'asset\r\n\x00unchanged'
            asset.write_bytes(payload)
            original_apply = tc.rcb_monitor_inject.apply

            def windows_text_write(*args, **kwargs):
                original_apply(*args, **kwargs)
                for name in ('instruction.md', 'README.md', 'task.toml'):
                    path = task / name
                    path.write_bytes(path.read_bytes().replace(b'\r\n', b'\n').replace(b'\n', b'\r\n'))

            with patch.object(tc.rcb_monitor_inject, 'apply', side_effect=windows_text_write):
                tc.normalize(task)
                before = {name: (task/name).read_bytes()
                          for name in ('instruction.md', 'README.md', 'task.toml', 'DIGEST')}
                self.assertTrue(all(b'\r\n' not in before[name]
                                    for name in ('instruction.md', 'README.md', 'task.toml')))
                self.assertEqual((task/'DIGEST').read_text().strip(), tc.digest(task))
                tc.normalize(task)
                self.assertEqual(before, {name: (task/name).read_bytes() for name in before})
            self.assertEqual(asset.read_bytes(), payload)

    def test_game_task_discovery_without_robot_sources(self):
        for benchmark, name in (
            ('MiniHack', 'minihack-room-i01-standard'),
            ('Crafter', 'crafter-survival-i01-realtime'),
        ):
            with self.subTest(benchmark=benchmark):
                task = tc.task_dir(name)
                self.assertTrue((task / 'task.toml').is_file())
                self.assertIn(task, tc.iter_tasks())
                self.assertEqual(task.parent, tc.bench_root(benchmark))
                self.assertEqual(ROOT / tc.task_relpath(name), task)
        self.assertTrue(tc.task_dir('minihack-room-i01-standard').is_relative_to(ROOT / 'game_first_exam/tasks'))
        self.assertFalse((ROOT / 'embodied_first_exam').exists())
        self.assertFalse((ROOT / 'tasks').exists())
        self.assertFalse((ROOT / 'website').exists())
        self.assertEqual(len(tc.iter_tasks()), len(set(tc.iter_tasks())))
        self.assertEqual(tc.check_layout(), [])

    def test_explicit_external_task_tree(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            task = root / 'minihack/minihack-room-i01-standard'
            task.mkdir(parents=True)
            (task / 'task.toml').write_text('')
            self.assertEqual(tc.task_dir(task.name, root), task)
            self.assertEqual(tc.iter_tasks(root), [task])

    def test_game_and_shared_images_resolve_without_duplicates(self):
        manifests = files_image.manifests()
        self.assertEqual(len({path.parent.name for path in manifests}), len(manifests))
        for name, parent in [('game-files', 'game_first_exam/images'), ('connection-files', 'images'), ('monitor', 'images')]:
            self.assertEqual(files_image.image_dir(name), ROOT / parent / name)
        self.assertIn(files_image.image_dir('game-files') / 'FILES.json', manifests)


if __name__ == '__main__':
    unittest.main()
