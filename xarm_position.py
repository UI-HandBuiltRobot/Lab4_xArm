#!/usr/bin/env python3
"""
Very simple xArm position writer.

Edit the CONFIG section below, then run:
    python set_motor_positions.py
"""

import time
import sys
import subprocess
from pathlib import Path
import xarm

# =========================
# CONFIG (edit this)
# =========================
PORT = 'USB'
USE_ANGLES = False  # False = TARGET_VECTOR is counts, True = TARGET_VECTOR is degrees

# One value per servo ID 1..6.
# Use None to skip a motor.
# Example counts: [500, 500, 500, 500, 500, 500]
# Example angles: [0.0, -20.0, 15.0, 0.0, 10.0, 0.0]
TARGET_VECTOR = [500, 500, 500, 500, 500, 500]

# Used only when USE_ANGLES is False
MOVE_TIME_MS = 1300
# =========================


def main() -> None:
    if len(TARGET_VECTOR) != 6:
        raise ValueError('TARGET_VECTOR must contain exactly 6 entries (servo IDs 1..6).')

    arm = xarm.Controller(PORT)
    print(f'Connected to xArm on {PORT}')
    print('Sending targets...')

    for servo_id, target in enumerate(TARGET_VECTOR, start=1):
        if target is None:
            continue
        if USE_ANGLES:
            arm.setPosition(servo_id, float(target), True)
        else:
            counts = max(0, min(1000, int(target)))
            arm.setPosition(servo_id, counts, MOVE_TIME_MS)
        time.sleep(0.01)

    print('Done.')
    time.sleep(2.5)
    for servo_id in range(1, 7):
        counts = int(arm.getPosition(servo_id))
        angle_deg = float(arm.getPosition(servo_id, True))
        print(f'{servo_id:>5}  {counts:>6}  {angle_deg:>10.2f}')
        



if __name__ == '__main__':
    main()
