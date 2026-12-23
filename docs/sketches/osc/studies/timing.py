# Copyright 2026 Timothy Place
# SPDX-License-Identifier: MIT
"""Virtual 48 kHz clock and sealed 64-frame windows. No device or wall clock."""
from collections import defaultdict, namedtuple
from itertools import cycle
from random import Random

BLOCK = 64
Sample = namedtuple("Sample", "sequence due fixed_error updated_error")


def actual(nominal):
    # The device runs 50 ppm fast. Round up to the first eligible frame.
    return (nominal * 20001 + 19999) // 20000


def study():
    for sequence in range(1, 60 * 64 + 1):
        nominal = sequence * 750
        due = actual(nominal)
        anchor, residual = divmod(nominal, 48000)
        updated = actual(anchor * 48000) + residual
        yield Sample(sequence, due, nominal - due, updated - due)


def admit(due, arrived):
    start = due - due % BLOCK
    # The earliest intersecting call is [start - 63, start + 1).
    if arrived <= start - (BLOCK - 1):
        return due
    # Move missed events to the first frame of the next available plan.
    available = arrived + BLOCK - 1
    return ((available + BLOCK - 1) // BLOCK) * BLOCK


def play(plans, lengths):
    first = 0
    stop = (max(plans) + 1) * BLOCK
    for length in cycle(lengths):
        if first >= stop:
            return
        assert 1 <= length <= BLOCK
        end = first + length
        for window in range(first // BLOCK, (end - 1) // BLOCK + 1):
            for offset, sequence in plans.get(window, ()):
                frame = window * BLOCK + offset
                if first <= frame < end:
                    yield frame, sequence
        first = end


def check(trace):
    assert max(abs(row.fixed_error) for row in trace) == 144
    assert max(abs(row.updated_error) for row in trace) == 3
    assert admit(127, 1) == 127
    assert admit(127, 2) == admit(127, 63) == 128
    jitter = Random(66)
    lost = late = 0
    expected = []
    plans = defaultdict(list)
    for row in trace:
        if row.sequence % 97 == 0:
            lost += 1
            continue
        arrival = row.due - 192 + jitter.randrange(129)
        applied = admit(row.due, arrival)
        assert applied >= row.due
        late += applied > row.due
        expected.append((applied, row.sequence))
        window, offset = divmod(applied, BLOCK)
        plans[window].append((offset, row.sequence))
    expected.sort()
    for slots in plans.values():
        slots.sort()
    for lengths in [(64,), (1, 64), (3, 17, 64, 31)]:
        assert list(play(plans, lengths)) == expected
    assert (lost, late, len(expected)) == (39, 889, 3801)
    print(f"{lost} lost, {late} deferred, {len(expected)} delivered across three partitions")


if __name__ == "__main__":
    check(list(study()))
