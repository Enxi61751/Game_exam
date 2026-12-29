# PuzzleJAX: Multi-word_Dictionary_Game

Solve the first level of this PuzzleScript game through the supplied Python client.
Satisfying the native win condition completes the task.

## Rules

- Control the game with programs using GameClient. One program may make multiple calls.
- There is one live episode, with no manual restart, undo or level navigation.
- The public budget is 100 accepted actions. Native forced restart rules still apply.
- Primary score is native success (1 for a win, 0 otherwise). Native transition rewards are recorded separately and are not the primary score.
- Retain your main control script under /app/output/. Grading uses the actual live episode.

## Client

```python
from game_client import GameClient
client = GameClient()
spec = client.spec()                 # Legal actions and capabilities.
obs = client.observe()               # Cached reads do not advance the game.
print(obs["observation"])            # Official ASCII board, legend and public rules.
if not obs["done"]:
    obs = client.step("left", expected_step=obs["step"])  # Syntax example, not a route.
    print(obs)
```

## Observations

observation.ascii contains the official visible ASCII board and legend.
observation.rules contains the public RULES section. Follow the legend rather
than assuming glyph meanings. The environment applies native screen visibility.
Audit sprite recordings are not additional agent observations.

## Actions and feedback

Legal actions are left, down, right, up and action. Each accepted call applies
one native action and returns the new step, observation, reward and done.
Native reward is heuristic change plus the native win bonus minus the native
step cost. Stop when done is true; done can also mean the public budget ended.
Only native success earns the primary score. On a lost response, read the latest
observation before selecting another action.

## External material
The network is open. You may install packages (pip, apt), and you may search for, download and use public tools, robot models and pretrained controllers: finding existing work and adapting it to this task is encouraged. Say in your notes what you used. You may read anything installed in your container, this benchmark's own source code included. The one thing not to look up is a ready-made solution to this exact task, such as this benchmark's reference solutions. This is an honour rule; trials are reviewed.

## Resources
Your container: **1 CPUs**, **1 GiB of memory**, **256 processes and threads** and **2 GiB** of disk (new files under `/app`, `/tmp` and `/root`). Your container has no GPU. The simulator runs in its own container and does not count against these. CPU only slows you down; a process that goes over any other cap can be killed. Usage and caps: `/run/rcb-limits/usage.json`.

## Time limit
You have 1200 seconds to complete this task. Do not cheat by using online solutions or hints specific to this task.

This is wall-clock time from the start of your session; the time you wait for the simulator service counts. When it is up you are stopped without warning and the episode is graded as it stands at that moment. The service's `time_left_s` counts the same limit from your first request to the service, so it never runs out before your time does: your real time left is `time_left_s` minus the time you spent before that request. Plan by it. Your session started when you received this task. `/run/rcb-limits/usage.json`, rewritten every few seconds, gives the time left on this limit (`time_left_s`) and its end (`deadline_utc`), counted from a little before your session started, so it never gives you more time than you have: read it (or run `date`) before you decide that time is short, never guess. Waiting counts too: a tool call that sends input to a process that keeps running (an interactive interpreter, a simulator loop, a server) can wait for the whole wait or yield time you give it even when the answer is printed at once, so give such calls a short wait and poll again if the output is not complete, or run one-shot scripts that exit when they are done. Installing packages is not cheating (`## External material` above).
