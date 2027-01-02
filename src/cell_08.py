# Notebook cell 08 (exported): invoke the multi-worker solver runner.
#
# The notebook form of this cell was a shell line:
#   !UNSLOTH_DISABLE_STATISTICS=1 TRITON_PTXAS_PATH=/usr/local/cuda/bin/ptxas \
#       OMP_NUM_THREADS=12 python starter.py --end-time {global_end_time}
# Kept here as an equivalent subprocess call so the file is valid Python in
# the repository (compileall must pass). {global_end_time} is interpolated by
# the notebook from cell_01; outside the notebook we recompute the same
# 12-hour budget cell_01 uses.
import os
import subprocess
import sys
import time


def main() -> None:
    try:
        end_time = global_end_time  # noqa: F821 -- set by cell_01 in notebook flow
    except NameError:
        end_time = time.time() + 12 * 3600 - 600

    env = {
        **os.environ,
        "UNSLOTH_DISABLE_STATISTICS": "1",
        "TRITON_PTXAS_PATH": "/usr/local/cuda/bin/ptxas",
        "OMP_NUM_THREADS": "12",
    }
    subprocess.run(
        [sys.executable, "starter.py", "--end-time", str(end_time)],
        env=env,
        check=True,
    )


if __name__ == "__main__":
    main()
