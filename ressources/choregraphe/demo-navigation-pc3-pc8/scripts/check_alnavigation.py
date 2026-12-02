#!/usr/bin/env python2
from __future__ import print_function

import argparse
import sys

from common import DEFAULT_CONFIG, connect, load_config, print_required_methods


def main():
    parser = argparse.ArgumentParser(
        description="Check Pepper's NAOqi connection and ALNavigation methods. Does not move the robot."
    )
    parser.add_argument("--config", default=DEFAULT_CONFIG)
    args = parser.parse_args()

    try:
        config = load_config(args.config)
        session, navigation = connect(config["robot_ip"], config["port"])
    except (ImportError, IOError, ValueError, RuntimeError) as error:
        print("Preflight failed: {0}".format(error), file=sys.stderr)
        return 1

    try:
        system = session.service("ALSystem")
        print("NAOqi version: {0}".format(system.version()))
        return 0 if print_required_methods(navigation) else 2
    finally:
        try:
            session.close()
        except RuntimeError as error:
            print("Could not close NAOqi session: {0}".format(error), file=sys.stderr)


if __name__ == "__main__":
    sys.exit(main())
