#!/usr/bin/env python2
from __future__ import print_function

import argparse
import sys

from common import (
    connect,
    DEFAULT_CONFIG,
    load_config,
    print_required_methods,
    require_positive_float,
    require_xy,
    resolve_future,
    robot_pose_and_uncertainty,
)


def main():
    parser = argparse.ArgumentParser(
        description="Localize at PC 3 and optionally navigate to PC 8."
    )
    parser.add_argument("--config", default=DEFAULT_CONFIG)
    parser.add_argument("--execute", action="store_true")
    parser.add_argument("--confirm-room-empty", action="store_true")
    parser.add_argument("--supervisor-present", action="store_true")
    args = parser.parse_args()

    if args.execute and not (args.confirm_room_empty and args.supervisor_present):
        parser.error(
            "Movement requires --confirm-room-empty and --supervisor-present."
        )

    try:
        config = load_config(args.config)
        map_path = config.get("map_path")
        if not map_path or map_path == "SET_PATH_RETURNED_BY_SAVE_EXPLORATION":
            raise ValueError(
                "Set map_path in config.json to the saved .explo path on Pepper."
            )
        start_guess = require_xy(
            config.get("pc3_start_guess_xy"),
            "pc3_start_guess_xy",
        )
        if args.execute and config.get("motion_enabled") is not True:
            raise ValueError("Set motion_enabled to true only after supervised preflight.")
        if args.execute:
            target_xy = require_xy(config.get("pc8_target_xy"), "pc8_target_xy")
            max_uncertainty = require_positive_float(
                config.get("max_xy_uncertainty_m"),
                "max_xy_uncertainty_m",
            )

        session, navigation = connect(config["robot_ip"], config["port"])
    except (ImportError, IOError, ValueError, RuntimeError) as error:
        print("Navigation preflight failed: {0}".format(error), file=sys.stderr)
        return 1

    localization_started = False
    motion = None
    try:
        if not print_required_methods(navigation):
            return 2

        loaded = resolve_future(navigation.loadExploration(map_path))
        if loaded is False:
            raise RuntimeError("Pepper could not load the exploration map.")
        resolve_future(navigation.relocalizeInMap(start_guess))
        localization_started = True
        navigation.startLocalization()
        pose, uncertainty = robot_pose_and_uncertainty(
            navigation.getRobotPositionInMap()
        )
        print("Localized pose [x, y, theta]: {0}".format(pose))
        print("XY uncertainty radii [m]: {0}".format(uncertainty))

        if not args.execute:
            print("Preflight only: Pepper was localized but no destination was sent.")
            return 0

        if max(uncertainty) > max_uncertainty:
            print(
                "Localization uncertainty exceeds configured limit; not moving.",
                file=sys.stderr,
            )
            return 3

        motion = session.service("ALMotion")
        print("Sending the fixed PC 8 target. Keep the route clear.")
        result = resolve_future(
            navigation.navigateToInMap(
                [target_xy[0], target_xy[1], 0.0]
            )
        )
        print("Navigation result code: {0}".format(result))
        if result not in (0, 3):
            print("Pepper did not report a successful arrival.", file=sys.stderr)
            return 4

        print("Navigation completed. Verify the physical endpoint before reporting success.")
        return 0
    except KeyboardInterrupt:
        print("Navigation interrupted by operator.", file=sys.stderr)
        if motion is not None:
            try:
                motion.stopMove()
            except RuntimeError as error:
                print("Could not send stopMove: {0}".format(error), file=sys.stderr)
        return 130
    except RuntimeError as error:
        print("Navigation failed: {0}".format(error), file=sys.stderr)
        if motion is not None:
            try:
                motion.stopMove()
            except RuntimeError as stop_error:
                print("Could not send stopMove: {0}".format(stop_error), file=sys.stderr)
        return 1
    finally:
        if localization_started:
            try:
                navigation.stopLocalization()
            except RuntimeError as error:
                print("Could not stop localization: {0}".format(error), file=sys.stderr)
        try:
            session.close()
        except RuntimeError as error:
            print("Could not close NAOqi session: {0}".format(error), file=sys.stderr)


if __name__ == "__main__":
    sys.exit(main())
