from __future__ import print_function

import json
import math
import os


DEFAULT_CONFIG = os.path.normpath(
    os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "config.json")
)


REQUIRED_NAVIGATION_METHODS = (
    "explore",
    "saveExploration",
    "loadExploration",
    "relocalizeInMap",
    "startLocalization",
    "stopLocalization",
    "getRobotPositionInMap",
    "navigateToInMap",
)


def load_config(path):
    with open(path, "r") as config_file:
        config = json.load(config_file)

    robot_ip = config.get("robot_ip")
    if not robot_ip or robot_ip == "SET_ROBOT_IP":
        raise ValueError("Set robot_ip in config.json.")

    port = config.get("port")
    if type(port) is not int or port <= 0:
        raise ValueError("config.json port must be a positive integer.")

    return config


def connect(robot_ip, port):
    import qi

    session = qi.Session()
    session.connect("tcp://{0}:{1}".format(robot_ip, port))
    navigation = session.service("ALNavigation")
    return session, navigation


def method_names(navigation):
    return set(
        str(method).split("(")[0].split("::")[-1]
        for method in navigation.getMethodList()
    )


def resolve_future(value):
    value_method = getattr(value, "value", None)
    if callable(value_method):
        return value_method()
    return value


def require_xy(value, field_name):
    if not isinstance(value, list) or len(value) != 2:
        raise ValueError("{0} must be a two-number list [x, y].".format(field_name))

    try:
        return [float(value[0]), float(value[1])]
    except (TypeError, ValueError):
        raise ValueError("{0} must contain numeric x and y values.".format(field_name))


def require_positive_float(value, field_name):
    try:
        number = float(value)
    except (TypeError, ValueError):
        raise ValueError("{0} must be a positive number.".format(field_name))

    if number <= 0 or math.isnan(number) or math.isinf(number):
        raise ValueError("{0} must be a finite positive number.".format(field_name))
    return number


def robot_pose_and_uncertainty(value):
    value = resolve_future(value)
    if not isinstance(value, (list, tuple)) or len(value) < 2:
        raise RuntimeError("Unexpected getRobotPositionInMap response: {0!r}".format(value))

    pose = value[0]
    uncertainty = value[1]
    if len(pose) < 3 or len(uncertainty) < 2:
        raise RuntimeError("Incomplete localized pose response: {0!r}".format(value))

    pose_xytheta = [float(pose[0]), float(pose[1]), float(pose[2])]
    xy_uncertainty = [abs(float(uncertainty[0])), abs(float(uncertainty[1]))]
    return pose_xytheta, xy_uncertainty


def print_required_methods(navigation):
    available = method_names(navigation)
    missing = [method for method in REQUIRED_NAVIGATION_METHODS if method not in available]

    print("ALNavigation proxy connected.")
    if missing:
        print("Required methods missing: {0}".format(", ".join(missing)))
        return False

    print("Required map-navigation methods are present.")
    return True
