# Choregraphe / NAOqi bundle — PC 3 → PC 8

This folder contains Python 2.7 NAOqi helpers for the proposed one-room Pepper navigation demo. The scripts use `ALNavigation` map APIs documented for NAOqi 2.5. Those exploration/localization APIs are experimental; **the bundle has not been tested on the CERI Pepper**.

The bundle is intentionally not motion-ready until the robot IP, saved map, start estimate, target coordinates, and measured localization threshold are filled in. `config.example.json` is a template; copy it to `config.json`. `config.json` and generated `.explo` maps are ignored by Git.

## Requirements

- Choregraphe/NAOqi version and `ALNavigation` methods verified on the actual lab Pepper.
- Python 2.7 with the `qi` module from the provided NAOqi SDK.
- Lab approval, a cleared TP room, and a supervisor who knows the lab's stop procedure.
- A recorded PC 3 starting pose and a safe open target area near PC 8.

Do not run mapping or navigation with people in the robot's path. Keep a supervisor beside Pepper. Never use this prototype to guide a person with a visual impairment.

## 1. Configure and check the robot

1. Copy `config.example.json` to `config.json`.
2. Set `robot_ip` to the lab Pepper IP. Do not add credentials.
3. Use the Python 2.7 interpreter that can import the provided NAOqi `qi` module.
4. From this folder, run the no-motion service check:

```sh
python2 scripts/check_alnavigation.py
```

The check reports the robot NAOqi version and whether required `ALNavigation` methods are exposed. Stop here if the service or any required method is missing.

## 2. Create and save a map

Do this once in the cleared room, under supervision. Choose a small exploration radius based on the actual room and the supervisor's approval. `explore` physically moves Pepper.

```sh
python2 scripts/build_map.py --radius-m <approved-radius> \
  --execute --confirm-room-empty --supervisor-present
```

The script prints the saved `.explo` path on Pepper. Put that path in `config.json`. Load/localize the map and inspect `getMetricalMap` using the lab-approved visualization workflow before setting target coordinates. The helper does not guess PC coordinates.

## 3. Set the map coordinates

Fill these fields in `config.json` from the saved map and supervised measurements:

- `pc3_start_guess_xy`: approximate map-frame x/y at the fixed PC 3 start pose.
- `pc8_target_xy`: map-frame x/y for a clear stopping point near PC 8, not under a desk.
- `max_xy_uncertainty_m`: a conservative threshold established from repeated localization tests.
- Keep `motion_enabled` set to `false` until the supervisor has approved live motion.

Large PC labels on monitors are for the audience; these scripts do not read them.

## 4. Localize without sending a destination

Place Pepper at the recorded PC 3 pose, in the same orientation used for the map. This command loads the map, relocalizes Pepper, starts localization, reports pose/uncertainty, then stops localization. It does not call a navigation target:

```sh
python2 scripts/navigate_pc3_pc8.py
```

Repeat this preflight from the same start pose. Do not enable movement unless the pose is stable and the measured uncertainty threshold is appropriate.

## 5. Explicitly enabled navigation

Only after the map and target have been validated, set `motion_enabled` to `true` and execute from the approved, empty room:

```sh
python2 scripts/navigate_pc3_pc8.py \
  --execute --confirm-room-empty --supervisor-present
```

This sends one fixed target near PC 8. `Ctrl+C` attempts to stop the motion and localization; it is not a substitute for the lab's physical/operator stop procedure. Verify the robot's actual endpoint before calling the run successful.

## Choregraphe role

Use Choregraphe to connect to Pepper, inspect the robot, and run speech/status behaviors if desired. The experimental map/localization calls are made by these NAOqi scripts rather than a prebuilt Choregraphe `Say` flow. The provided sample folder has no map or PC coordinates because those must be collected in the actual room.

## Files

- `config.example.json` — safe, incomplete configuration template.
- `scripts/check_alnavigation.py` — service/API check; no motion.
- `scripts/build_map.py` — explicitly gated map exploration; moves Pepper.
- `scripts/navigate_pc3_pc8.py` — localization preflight by default; target navigation only with explicit gates.
- `scripts/common.py` — shared connection, validation, and response helpers.

See the [project proposal](../../../projet/proposition-demo-navigation-pc3-pc8.md) for feasibility, acceptance criteria, and fallback.
