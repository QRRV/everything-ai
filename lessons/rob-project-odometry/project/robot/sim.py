# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT-0
"""The simulated robot of your project, from the Everything AI course (lesson rob-project-odometry).
De gesimuleerde robot van je project, van de Everything AI-course (les rob-project-odometry).

A robot on two wheels, 0.2 m apart, with an encoder on each wheel that counts one tick for every millimeter the
wheel turns. Its right wheel is a little smaller than the program thinks, and both wheels slip a little by chance:
the encoders never see either. A robot is a dictionary, so it can be copied and driven again."""
import math
import random

WIDTH = 0.2              # meters between the two wheels
METERS_PER_TICK = 0.001  # one tick of an encoder: 1 mm of turning
DT = 0.01                # one time step: 0.01 seconds
SMALLER = 0.01           # the right wheel is 1% smaller than the program thinks
SLIP = 0.02              # the wheels slip by chance: 2% of a step, up or down

# The course of your robot: (left speed, right speed, time steps), the speeds in meters per second.
# 2 m straight ahead, a quarter turn to the left on the spot, 1 m, a quarter turn, and the same again: a lap.
LAP = [(0.5, 0.5, 400), (-0.157, 0.157, 100), (0.5, 0.5, 200), (-0.157, 0.157, 100),
       (0.5, 0.5, 400), (-0.157, 0.157, 100), (0.5, 0.5, 200), (-0.157, 0.157, 100)]


def new_robot(seed=0):
    """A robot at the origin, facing along the x axis. The seed fixes its slip: the same seed drives the same way."""
    return {"pose": (0.0, 0.0, 0.0), "counted": [0.0, 0.0], "random": random.Random(seed)}


def _ticks(robot, side, meters):
    """The whole ticks an encoder counts for `meters` of turning; the part of a tick that is left waits for the next."""
    robot["counted"][side] += meters / METERS_PER_TICK
    whole = math.floor(robot["counted"][side] + 1e-9)
    robot["counted"][side] -= whole
    return whole


def move(robot, left_speed, right_speed):
    """Drive one time step of DT seconds with these wheel speeds, and give back (left_ticks, right_ticks): the ticks
    the two encoders counted in that step. robot["pose"] is where the robot really is afterwards."""
    left_turned, right_turned = left_speed * DT, right_speed * DT
    ticks = (_ticks(robot, 0, left_turned), _ticks(robot, 1, right_turned))
    rng = robot["random"]
    left = left_turned * (1 + rng.gauss(0, SLIP))
    right = right_turned * (1 - SMALLER) * (1 + rng.gauss(0, SLIP))
    x, y, heading = robot["pose"]
    distance, turn = (left + right) / 2, (right - left) / WIDTH
    middle = heading + turn / 2
    robot["pose"] = (x + distance * math.cos(middle), y + distance * math.sin(middle), heading + turn)
    return ticks
