#!/usr/bin/env python2
from __future__ import print_function

import argparse
import sys

from common import (
    DEFAULT_CONFIG,
    connect,
    load_config,
    print_required_methods,
    require_positive_float,
    resolve_future,
)


def main():
    parser = argparse.ArgumentParser(
        description="Explore and save a Pepper map. This command moves Pepper."
    )
    parser.add_argument("--config", default=DEFAULT_CONFIG)
    parser.add_argument("--radius-m", type=float, required=True)
    parser.add_argument("--execute", action="store_true")
    parser.add_argument("--confirm-room-empty", action="store_true")
    parser.add_argument("--supervisor-present", action="store_true")
    args = parser.parse_args()

    try:
        radius = require_positive_float(args.radius_m, "--radius-m")
    except ValueError as error:
        parser.error(str(error))
    if not args.execute:
        print("Dry run: map exploration was not started.")
        print("To move Pepper, pass --execute after the room and radius are approved.")
        return 0
    if not args.confirm_room_empty or not args.supervisor_present:
        parser.error(
            "Movement requires --confirm-room-empty and --supervisor-present."
        )

    try:
        config = load_config(args.config)
        session, navigation = connect(config["robot_ip"], config["port"])
    except (ImportError, IOError, ValueError, RuntimeError) as error:
        print("Map setup failed: {0}".format(error), file=sys.stderr)
        return 1

    motion = None
    try:
        if not print_required_methods(navigation):
            return 2

        motion = session.service("ALMotion")
        posture = session.service("ALRobotPosture")
        print("Starting supervised exploration. Keep the route clear.")
        motion.wakeUp()
        posture.goToPosture("StandInit", 0.5)

        result = resolve_future(navigation.explore(radius))
        if result != 0:
            print("Exploration did not succeed (code {0}).".format(result), file=sys.stderr)
            return 3

        map_path = resolve_future(navigation.saveExploration())
        if not map_path:
            print("Exploration returned no saved map path.", file=sys.stderr)
            return 4

        print("Map saved on the robot: {0}".format(map_path))
        print("Copy this path into config.json, then inspect the map before navigation.")
        return 0
    except KeyboardInterrupt:
        print("Exploration interrupted by operator.", file=sys.stderr)
        return 130
    except RuntimeError as error:
        print("Exploration failed: {0}".format(error), file=sys.stderr)
        return 1
    finally:
        if motion is not None:
            try:
                motion.stopMove()
            except RuntimeError as error:
                print("Could not send stopMove: {0}".format(error), file=sys.stderr)
        try:
            navigation.stopExploration()
        except RuntimeError as error:
            print("Could not stop exploration service: {0}".format(error), file=sys.stderr)
        try:
            session.close()
        except RuntimeError as error:
            print("Could not close NAOqi session: {0}".format(error), file=sys.stderr)


if __name__ == "__main__":
    sys.exit(main())
