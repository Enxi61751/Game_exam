# LOLPlay

This development suite requires a dedicated Windows desktop and a signed-in
League of Legends client. The upstream code and game are external.
Use the pinned commit and the paths in SOURCE.json to create a clean
upstream/ beside host.py. Preserve bytes, disable bytecode and install
pyautogui==0.9.54, pydirectinput-rgx==2.1.3, pygetwindow, pyperclip and Pillow.
For the offline tests set LOLPLAY_SOURCE to that extraction.

| Task | Objective | Evaluation |
| --- | --- | --- |
| Caitlyn (001) | 30 CS | On stop, at 100 inputs or at 600 seconds |
| Sion (004) | 2000 maximum health | At 600 seconds |

The game keeps running during reasoning. The first observation allows 600 s
for setup. The game clock starts at setup completion. The outer Harbor limit
is 1320 s. Fullscreen PNG observations may contain overlays. The host accepts
bounded computer_13 inputs and checks focus. Disable notifications. Setup
overwrites the first rune page, changes summoner spells and skin and saves
normal casting. Back up your settings before starting. Use only solo custom
games. Check for a residual game after interruptions.

Run `python -B host.py` for read-only readiness checks. Place relay.py at
`~/GameExam/LOLPlay/deployment/relay.py` on the Linux host, create the
private `~/GameExam/LOLPlay/runtime/bridge` directory with mode 0700 and set
RCB_GAME_BRIDGE to its absolute path there. For one approved native trial
run `python -B host.py --task 1 --ssh SERVER_ALIAS` on Windows. Use a trusted
SSH alias. Select the matching realtime family and an authorized native Harbor
agent on Linux. The simulator alone mounts the private socket directory.

The supplied profile requires the original summoner spells. Local trials
with Ghost and Heal were connectivity checks only. No live model results are
included. Upstream dynamics, scoring and desktop input require the external
environment. The independent verifier checks compact evidence from the
trusted host. It cannot replay or authenticate arbitrary desktop sessions.
