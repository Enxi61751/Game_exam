"""Current-state legality and trusted private initialization; no native engines."""
import copy
import json
from pathlib import Path
import tempfile
import unittest

from test_game_service import Backend, ROOT, instance
from contracts import Capabilities
from grade import grade
from config_schema import validate_instance
from server import EnvironmentFault, Game, InvalidAction


class RuntimeSecurity(unittest.TestCase):
    def test_dynamic_rejection_preserves_budget_state_and_rng(self):
        class Checked(Backend):
            def validate_action(self, action):
                if action == 'noop':
                    raise ValueError('not legal this turn')
        with tempfile.TemporaryDirectory() as out:
            game = Game(Checked(), instance(), out)
            try:
                before = game.adapter.fingerprint()
                with self.assertRaises(InvalidAction):
                    game.submit({'action':'noop','expected_step':0,'request_id':'bad'})
                self.assertEqual(game.steps, 0)
                self.assertEqual(game.invalid_actions, 1)
                self.assertEqual(game.adapter.fingerprint(), before)
                self.assertIsNone(game.final)
                game.submit({'action':'forward','expected_step':0,'request_id':'good'})
                self.assertEqual(game.steps, 1)
            finally:
                game.close()

    def test_mutating_validator_is_environment_fault_before_execution(self):
        class Broken(Backend):
            def validate_action(self, action):
                self.position += 1
                raise ValueError('invalid')
            def step(self, action):
                raise AssertionError('must not execute')
        with tempfile.TemporaryDirectory() as out:
            game = Game(Broken(), instance(), out)
            with self.assertRaises(EnvironmentFault):
                game.submit({'action':'noop','expected_step':0,'request_id':'bad'})
            self.assertEqual(game.steps, 0)
            self.assertEqual(game.final['reason'], 'environment_error')
            self.assertFalse(game.final['result_valid'])
            game.close()

    def test_private_seeds_are_not_public_and_are_bound_to_trusted_evidence(self):
        path = ROOT/'game_first_exam/tasks/llm4cardgame-match/llm4cardgame-match-uno-i01-standard/tests/instance.json'
        config = json.loads(path.read_text())
        seen = []
        class Private(Backend):
            def spec(self):
                return {'adapter_version':'1.0.0', 'capabilities':Capabilities(False,'text').to_dict(),
                        'action_schema':{'type':'string','pattern':'noop|forward|crash'}}
            def metrics(self):
                return {'native_score':0.0}
        def factory(execution, assets):
            seen.append(copy.deepcopy(execution))
            return Private()
        for _ in range(2):
            with tempfile.TemporaryDirectory() as out:
                game = Game.open(factory, config, None, out)
                self.assertIsNone(game.final)
                self.assertEqual(config['seed'], 0)
                public = json.dumps([game.spec(), game.observe()])
                for field in ('seed','opponent_seed'):
                    self.assertNotIn(str(seen[-1][field]), public)
                game.finalize('agent_finished')
                self.assertEqual(game.final['initialization']['seeds']['seed'], seen[-1]['seed'])
                self.assertEqual(grade(game.final,config,lambda f,i:None)['infra_error'],0)
                bad = copy.deepcopy(game.final)
                del bad['initialization']
                with self.assertRaises(ValueError):
                    grade(bad,config,lambda f,i:None)
                events=[json.loads(line) for line in (Path(out)/'episode.jsonl').read_text().splitlines()]
                self.assertEqual(len([e for e in events if e['event']=='private_initialization']),1)
                game.close()
        self.assertNotEqual(seen[0]['seed'], seen[1]['seed'])
        # Null initial hashes cannot silently disable checking for other games.
        bad=instance();bad['initial_state_sha256']=None
        with self.assertRaises(ValueError):validate_instance(bad)
        bad=instance();bad['seed_policy']='private-seed-v1'
        with self.assertRaises(ValueError):validate_instance(bad)


if __name__ == '__main__':
    unittest.main()
