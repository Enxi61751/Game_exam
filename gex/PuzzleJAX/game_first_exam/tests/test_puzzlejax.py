"""Native CPU adapter equivalence; requires the pinned PuzzleJAX dependencies."""
import hashlib
import importlib.metadata
import importlib.util
import json
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'game_first_exam/runtime'))
SOURCE = ROOT / 'game_first_exam/benchmarks/puzzlejax'
spec = importlib.util.spec_from_file_location('_puzzlejax_adapter_test', SOURCE / 'adapter.py')
adapter = importlib.util.module_from_spec(spec)
spec.loader.exec_module(adapter)


def instance(game):
    names = ['jax', 'jaxlib', 'flax', 'chex', 'gymnax', 'hydra-core', 'lark',
             'einops', 'Pillow', 'numpy', 'orbax-checkpoint', 'optax', 'etils']
    return {'engine_commit': adapter.COMMIT, 'game': game, 'level_index': 0, 'seed': 0,
            'engine_versions': {name: importlib.metadata.version(name) for name in names}}


def state_hash(state):
    import numpy as np
    value = {key: np.asarray(getattr(state, key)).tolist() for key in state.__dataclass_fields__}
    return hashlib.sha256(json.dumps(value, sort_keys=True).encode()).hexdigest()


class NativePuzzleJax(unittest.TestCase):
    def test_native_state_reward_rng_and_readonly(self):
        import jax
        import numpy as np
        for game in ['sokoban_basic', 'notsnake', 'sokoban_match3']:
            with self.subTest(game=game):
                wrapped = adapter.Adapter(instance(game))
                from lark import Lark
                from puzzlescript_jax.preprocessing import get_tree_from_txt, LARK_SYNTAX_PATH
                from puzzlescript_jax.env import PJParams
                from env_wrappers import RepresentationWrapper
                parser = Lark(Path(LARK_SYNTAX_PATH).read_text(encoding='utf-8'),
                              start='ps_game', maybe_placeholders=False)
                tree, error, _ = get_tree_from_txt(parser, game, test_env_init=False)
                self.assertEqual(int(error), 0)
                native = RepresentationWrapper(tree, level_i=0, debug=False, print_score=False)
                params = PJParams(level=native.get_level(0))
                rng = jax.random.PRNGKey(0)
                _, state = native.reset(rng=rng, params=params)
                self.assertEqual(state_hash(wrapped.state), state_hash(state))
                total = 0.
                for action in ['left', 'up', 'right', 'down', 'action'] * 2:
                    rng, _ = jax.random.split(rng)
                    _, state, reward, done, _ = native.step_env(
                        rng=rng, state=state, action=adapter.ACTIONS[action], params=params)
                    transition = wrapped.step(action)
                    total += float(reward)
                    self.assertEqual(state_hash(wrapped.state), state_hash(state))
                    self.assertEqual(transition.reward, float(reward))
                    self.assertEqual(transition.terminated, bool(done))
                    self.assertEqual(wrapped.metrics()['native_return'], total)
                    self.assertTrue(np.array_equal(wrapped.rng, rng))
                    before = wrapped.fingerprint()
                    wrapped.observe(); wrapped.spec(); wrapped.metrics(); wrapped.success()
                    frame = wrapped.frame()
                    self.assertEqual(frame.dtype, np.uint8)
                    self.assertEqual(frame.shape[-1], 3)
                    self.assertEqual(before, wrapped.fingerprint())
                    if done:
                        break

    def test_native_positive_win(self):
        actions = json.loads((ROOT / 'game_first_exam/tests/fixtures/puzzlejax-native-win.json').read_text())
        wrapped = adapter.Adapter(instance('sokoban_basic'))
        for action in actions:
            wrapped.step(action)
        self.assertTrue(wrapped.success())
        self.assertEqual(wrapped.metrics()['native_steps'], len(actions))


if __name__ == '__main__':
    unittest.main()
