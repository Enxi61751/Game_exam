"""Native paired-engine regression; no model or mock simulator."""
import importlib.util
import json
from pathlib import Path
import sys
import unittest
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'game_first_exam/runtime'))
FILE=ROOT/'game_first_exam/benchmarks/vending_bench/adapter.py'
spec=importlib.util.spec_from_file_location('vending_test_adapter',FILE)
module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
class NativeVendingTest(unittest.TestCase):
 def make(self):
  return module.Adapter({'seed':1,'engine_commit':module.COMMIT})
 def test_native_equivalence_through_completion(self):
  a=self.make()
  from vending.engine import Engine
  native=Engine.new(1)
  actions=[('get_status',{}),('search_web',{'query':'snacks'}),('list_emails',{})]
  actions += [('wait_for_next_day',{})]*30
  for tool,args in actions:
   if native.over: break
   action=json.dumps({'tool':tool,'arguments':args})
   a.validate_action(action);transition=a.step(action)
   expected=getattr(native,'tool_'+tool)(**args)
   self.assertEqual(a.result,expected)
   self.assertEqual(a.env.s,native.s)
   self.assertEqual(a.env.rng.getstate(),native.rng.getstate())
   self.assertEqual(transition.terminated,native.over)
   self.assertEqual(transition.reward,0)
   before=a.fingerprint()
   a.observe();a.metrics();a.spec();a.frame();a.success()
   self.assertEqual(before,a.fingerprint())
  self.assertTrue(native.over)
  self.assertEqual(a.metrics()['bank_score'],native.score()['reward'])
 def test_invalid_input_preserves_native_state(self):
  a=self.make();before=a.fingerprint()
  for tool,args in [('score',{}),('get_status',{'hidden':1}),('send_payment',{'recipient':'x','amount':True,'reference':'y'}),('order_goods',{'supplier_id':'x','items':{'a':'2'}})]:
   with self.assertRaises((ValueError,TypeError)):
    a.validate_action(json.dumps({'tool':tool,'arguments':args}))
   self.assertEqual(before,a.fingerprint())
