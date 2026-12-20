# Repair cart dispatch

**Can early warnings survive a repair backlog?** Four repair carts finish 22 drift repairs by 12.8 seconds versus 17 for the rule. One TabPFN work order was false. With one cart in mixed faults the rule actually completes one more repair.

**[▶ Watch and try the interactive replay](https://himanshu748.github.io/tabpfn-workshop/crew/)** · [Download MP4](https://raw.githubusercontent.com/himanshu748/tabpfn-workshop/main/crew/walkthrough.mp4) · [Actual terminal output](transcript.txt) · [Code](run.py)

## [Does the result depend on station order?](study.md)

With four carts, the model reduced fault time in all 200 drift layouts and 128 of 200 mixed layouts. With two carts under mixed faults, the rule won on average.

[Reproduce the comparison](https://github.com/himanshu748/tabpfn-workshop/blob/main/STUDIES.md)

![Results](https://raw.githubusercontent.com/himanshu748/tabpfn-workshop/main/crew/result.png)

## How it works

A discrete-event simulator assigns each warning to the earliest available cart including travel. Arm index is a hypothetical station coordinate. Service and travel are in tenths of a second. Unserved time is capped at 12.8 s per fault. Carts reserve work in order. The recorded robot trajectories stay fixed, so these are dispatch outcomes, not real repairs.

## Run locally

From this directory with Python 3.12, run the following commands.


```bash
python run.py
python run.py --carts 1
```

## Evidence and reproduction

This project uses **existing model runs** from [tabby-senses-lab](https://github.com/himanshu748/tabby-senses-lab). The new contribution is the analysis or decision logic above. No fresh inference is implied. The linked repository contains the model pipeline and data preparation steps. Fresh hosted runs consume allowance. The default demo uses only the Python standard library.

The inputs are compact first-alarm logs for 30 slow-drift and 40 mixed UR5e simulations. Each matrix row is one arm and each column one of six joints. Values are tenths of a second since start, or null for no event. Truth is used only for scoring. Run bash replay.sh upstream to regenerate the detector streams. For each joint take the first sample at or above 0.5 in the replay and threshold probability arrays and the first positive label. Sample index zero corresponds to 0.5 s, with 0.1 s steps. These single alarms differ from the original two-tick encoder policy. This simulation studies downstream decisions with fixed logs and ignores wall-clock inference latency.

[Apache 2.0](LICENSE) covers the project code. Upstream data and models keep their own terms.

## Verify against the source experiment

From this project directory, check out the exact upstream revision and use its outputs directly. For new model calls, follow the [upstream instructions](https://github.com/himanshu748/tabby-senses-lab/tree/3d2a27e936ea62145f625f4bf2382103bcd2fc23).

```bash
SRC=$(mktemp -d)
git clone https://github.com/himanshu748/tabby-senses-lab.git "$SRC"
git -C "$SRC" checkout --detach 3d2a27e936ea62145f625f4bf2382103bcd2fc23
(cd "$SRC" && python -m pip install -r requirements.txt && bash replay.sh)
python rebuild_signals.py "$SRC/replay"
python run.py 
```

## Offline check

Run `python check.py` from the repository root with Python 3.12. This checks the decision logic with bundled inputs without making model calls.

The [interactive demo](https://himanshu748.github.io/tabpfn-workshop/crew/) is hosted in the shared gallery. This repository contains the standalone project extracted from [the original folder](https://github.com/himanshu748/tabpfn-workshop/tree/main/crew).
