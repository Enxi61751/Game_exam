# PuzzleJAX: Harbor standard integration

Pinned native MIT source: smearle/script-doctor at
7b46a9a6f5ce82b8e9b66f3bc722d247b37ce93e. The actual JAX PuzzleScript engine
owns rules, rewards, native forced restarts and wins. No replacement engine or
custom model gateway is used. See vendor/LICENSE and vendor/SOURCE.json.

## Frozen smoke coverage

Three seed-0 first levels: sokoban_basic, notsnake and sokoban_match3. Native
left/down/right/up/action are the five actions. Agent input is the official
visible ASCII formatter, legend and public RULES section. No hidden full-board
data, manual restart, undo or level navigation is added. step_env is called
directly, as in the official LLM loop, to preserve terminal wins rather than
Gymnax-style automatic reset. Native forced restart rules remain unchanged.
The original loop's 100-action cap is a common budget; agent wall time is 1200
seconds. This is a coding-agent migration, not the full upstream evaluation.

observe() caches formatter output without state/PRNG changes. PYTHONHASHSEED=0
and exact CPU requirements are required. Linux initial hashes were captured
independently and matched again inside Harbor, not copied from Windows.
Invalid actions are rejected before PRNG advancement.

## Scoring and recording

Primary score is binary native win. Heuristic delta plus native win bonus minus
native step cost remains a separate native return. The action cap without a
win is a valid failure. An isolated offline verifier grades trusted sealed
records; the agent accesses only the public client, not engine state or source.

Native RGB sprites are audit-only and do not augment agent observations.
Exact integer 2x nearest-neighbor replication supplies even H.264 dimensions;
game state and native pixels are unchanged. The six-frame-per-second replay is
action playback, not agent wall-clock time.

## Additional levels

The puzzlejax-six suite adds Atlas Shrank, Lime Rick, Take Heart Lass,
Zen Puzzle Garden and Multi-word Dictionary Game alongside Not Snake.
It shares the same Not Snake task with puzzlejax. Each task uses level 0
and seed 0. Only basic Sokoban has a winning reference solution.
The rest exercise a short sequence of legal transitions.
The reconstructed verifier checks the native terminal flag, step count,
reward and win. This checkout does not contain evaluation runs.
