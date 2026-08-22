"""Independent exact replay of three small unsieved Barina worker blocks."""

from __future__ import annotations

import re
import subprocess
from pathlib import Path


WORKER = Path(
    "/private/tmp/collatz-literature-refresh.tC8558/"
    "build-xbarin-53c2a06/src/worker/worker"
)


def alpha_and_maximum(n: int) -> tuple[int, int]:
    start = n
    maximum = n
    alpha = 0
    while n >= start:
        n += 1
        a = (n & -n).bit_length() - 1
        alpha += a
        n = (n >> a) * (3**a) - 1
        maximum = max(maximum, n)
        b = (n & -n).bit_length() - 1
        n >>= b
    return alpha, maximum


def replay(task_id: int, task_size: int) -> tuple[int, int, int, int]:
    lower = task_id << task_size
    upper = (task_id + 1) << task_size
    checksum = 0
    maximum = 0
    maximum_offset = 0
    tested = 0
    for n in range(max(1, lower), upper):
        if n % 4 != 3:
            continue
        alpha, orbit_maximum = alpha_and_maximum(n)
        checksum += alpha
        tested += 1
        if orbit_maximum > maximum:
            maximum = orbit_maximum
            maximum_offset = n - lower
    return checksum, maximum, maximum_offset, tested


def worker_result(task_id: int, task_size: int) -> tuple[int, int, int]:
    run = subprocess.run(
        [str(WORKER), "-t", str(task_size), str(task_id)],
        check=True,
        capture_output=True,
        text=True,
    )
    fields = {}
    for key in ("CHECKSUM", "MAXIMUM", "MAXIMUM_OFFSET"):
        match = re.search(rf"^{key}.*?([0-9]+)(?:\s|$)", run.stdout, re.MULTILINE)
        if match is None:
            raise RuntimeError(f"missing {key} in worker output:\n{run.stdout}")
        fields[key] = int(match.group(1))
    return fields["CHECKSUM"], fields["MAXIMUM"], fields["MAXIMUM_OFFSET"]


def main() -> None:
    cases = [(0, 16), (1, 16), (0, 20)]
    for task_id, task_size in cases:
        independent = replay(task_id, task_size)
        worker = worker_result(task_id, task_size)
        assert independent[:3] == worker
        print(
            f"task={task_id} task_size={task_size} "
            f"checksum={worker[0]} maximum={worker[1]} "
            f"maximum_offset={worker[2]} tested={independent[3]} PASS"
        )


if __name__ == "__main__":
    main()
