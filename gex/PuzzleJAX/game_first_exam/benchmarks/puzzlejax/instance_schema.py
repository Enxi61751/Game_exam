"""Validate the frozen ASCII PuzzleJAX tasks."""
SCHEMA_VERSION='1.0.0'
BENCHMARK='puzzlejax'
FIELDS={'engine_commit','game','level_index','engine_versions'}
METRICS={'success','native_return'}
PROFILES={'official-ascii-rules-v1'}
REDUCERS={('family_macro','1.0.0')}
RECORD_PUBLIC_OBSERVATIONS=True
def validate(v):
 if v['engine_commit']!='7b46a9a6f5ce82b8e9b66f3bc722d247b37ce93e':raise ValueError('unsupported PuzzleJAX commit')
 if v['game'] not in ['atlas shrank', 'limerick', 'Multi-word_Dictionary_Game', 'notsnake', 'sokoban_basic', 'sokoban_match3', 'Take_Heart_Lass', 'Zen_Puzzle_Garden'] or v['env_id']!=v['game']:raise ValueError('unsupported PuzzleJAX game')
 if type(v['level_index']) is not int or v['level_index']<0:raise ValueError('invalid level index')
 if v['max_steps']!=100 or type(v['max_steps']) is not int:raise ValueError('official LLM loop budget is 100 actions')
 if v['engine_versions'].get('jax')!='0.7.1' or v['engine_versions'].get('flax')!='0.11.2':raise ValueError('unsupported JAX runtime')
