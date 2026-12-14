# Loaf Achieved

A flour-dusted kitchen robot hoists a lopsided sourdough loaf overhead like a
trophy — proud, slightly crooked, and very pleased with itself. One arm is
raised in triumph, the other steadies the loaf, and a dusting of flour covers
both the robot and the counter below.

The loaf leans noticeably to one side, its scored crust split open along the
top, while the robot's round eyes stare up at it as if this were the single
greatest bake in history. That gap between the imperfect loaf and the total
ceremony is the whole joke: loaf, achieved.

## How to run

```bash
python3 main.py
# or, with an explicit output directory:
MAKEFUN_OUTPUT_DIR=/output python3 main.py
```

This copies `loaf.jpg` (1024x1024 JPEG) byte-for-byte to `entry.png` in the
directory named by the `MAKEFUN_OUTPUT_DIR` environment variable, or to a
local `output/` directory when that variable is not set, creating the output
directory if needed. The script first checks that the source image exists, is
non-empty, starts with JPEG magic bytes, and is no larger than 1 MiB, then
verifies the written file has the same size as the source. No third-party
packages are required — only the Python standard library.

## Badges

[![make.fun · u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7](https://make.fun/badge/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7.svg)](https://make.fun/bounty/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7)
[![rank](https://make.fun/badge/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7/fsrx123/loaf-robot-sourdough/rank.svg)](https://make.fun/bounty/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7)
[![reward](https://make.fun/badge/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7/fsrx123/loaf-robot-sourdough/reward.svg)](https://make.fun/bounty/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7)

Entry for the make.fun bounty: https://make.fun/bounty/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7
