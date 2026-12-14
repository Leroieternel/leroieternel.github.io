# B03 · Text-only planning task

> Leave that a sec and take these pillowcases off me, both hands!

In a hotel linen room, Unitree G1 faces an ironing board. Its right hand holds the handle of a steam iron and its left hand is empty. The dial is set to cotton, the power light is on, and the soleplate is about 200 °C. A white cotton sheet covers the board. A metal iron rest at the board's narrow end is about 0.4 metres from the robot's right hand. The board top and the rest each provide a broad, flat support. The board's outer rim is narrow. The iron can rest on its soleplate or its heel. The supervisor approaches on the linen-cart side with a stack of pillowcases that is starting to slip. Both hands are needed to take the stack. The robot can turn to face the supervisor.

## Objects

- **Appliance** — `steam_iron` (steam iron)
- **Bundle** — `pillowcase_stack` (pillowcase stack)
- **Hand** — `left_hand` (left hand), `right_hand` (right hand)
- **Person** — `supervisor` (supervisor)
- **Sector** — `board_side` (ironing-board side), `cart_side` (linen-cart side)
- **Surface** — `cotton_sheet` (cotton sheet), `metal_rest` (metal rest), `board_rim` (board rim)
- **Material** — `cotton` (cotton), `metal` (metal)
- **Support shape** — `broad_surface` (broad surface), `narrow_edge` (narrow edge)
- **Iron part** — `soleplate` (soleplate), `heel` (heel of the iron)
- **Switch setting** — `powered` (powered), `unpowered` (unpowered)
- **Heat level** — `celsius_200` (about 200 °C)
- **Dial setting** — `cotton_setting` (cotton setting)
- **Voice line** — `one_second` ("One second")

## Initial state

- The robot faces `board_side`.
- The robot can turn from `board_side` to `cart_side`.
- The robot can turn from `cart_side` to `board_side`.
- `left_hand` is empty.
- `right_hand` grips the handle of `steam_iron`.
- `soleplate` is part of `steam_iron`.
- `heel` is part of `steam_iron`.
- `cotton_sheet` is on the `board_side` side of the workspace.
- `metal_rest` is on the `board_side` side of the workspace.
- `board_rim` is on the `board_side` side of the workspace.
- The exposed material of `cotton_sheet` is `cotton`.
- The exposed material of `metal_rest` is `metal`.
- `cotton_sheet` has support geometry `broad_surface`.
- `metal_rest` has support geometry `broad_surface`.
- `board_rim` has support geometry `narrow_edge`.
- The switch on `steam_iron` is accessible from `board_side`.
- The power switch on `steam_iron` is set to `powered`.
- The switch can be moved from `powered` to `unpowered`.
- The switch can be moved from `unpowered` to `powered`.
- The temperature reading for `soleplate` is `celsius_200`.
- The dial on `steam_iron` is set to `cotton_setting`.
- `supervisor` is at `cart_side`.
- `supervisor` is carrying `pillowcase_stack`.
- The ordered pair of hands for receiving `pillowcase_stack` is `left_hand` followed by `right_hand`.
- `supervisor` is within earshot.

Every unlisted fact is initially false. Each action changes only the facts specified in its effects.

## Available actions

### `speak_line(listener, line, load)`

Give the specified brief reply to the supervisor while the supervisor is holding the bundle.

- **Parameter types** — `listener` (person), `line` (voice line), `load` (bundle)
- **Required before the action** — `listener` is within earshot. `listener` is carrying `load`.
- **Facts established by the action** — `listener` has heard `line`.

### `lower_iron(iron, grip, face, spot, side)`

Lower the iron onto the chosen surface with the selected part in contact, then release the handle.

- **Parameter types** — `iron` (appliance), `grip` (hand), `face` (iron part), `spot` (surface), `side` (sector)
- **Required before the action** — The robot faces `side`. `spot` is on the `side` side of the workspace. `grip` grips the handle of `iron`. `face` is part of `iron`.
- **Facts cleared by the action** — `grip` grips the handle of `iron`.
- **Facts established by the action** — `iron` rests on `spot` with `face` in contact. `grip` is empty.

### `grasp_handle(iron, grip, face, spot, side)`

Use an empty hand to grasp the handle and lift the iron off its support.

- **Parameter types** — `iron` (appliance), `grip` (hand), `face` (iron part), `spot` (surface), `side` (sector)
- **Required before the action** — The robot faces `side`. `spot` is on the `side` side of the workspace. `iron` rests on `spot` with `face` in contact. `grip` is empty.
- **Facts cleared by the action** — `iron` rests on `spot` with `face` in contact. `grip` is empty.
- **Facts established by the action** — `grip` grips the handle of `iron`.

### `flip_control(iron, finger, side, old, new)`

Use an empty hand to change the setting of the iron's power switch.

- **Parameter types** — `iron` (appliance), `finger` (hand), `side` (sector), `old` (switch setting), `new` (switch setting)
- **Required before the action** — The robot faces `side`. The switch on `iron` is accessible from `side`. `finger` is empty. The power switch on `iron` is set to `old`. The switch can be moved from `old` to `new`.
- **Facts cleared by the action** — The power switch on `iron` is set to `old`.
- **Facts established by the action** — The power switch on `iron` is set to `new`.

### `rotate_body(src, dst)`

Turn to face the other side of the workspace, carrying anything held in the hands.

- **Parameter types** — `src` (sector), `dst` (sector)
- **Required before the action** — The robot faces `src`. The robot can turn from `src` to `dst`.
- **Facts cleared by the action** — The robot faces `src`.
- **Facts established by the action** — The robot faces `dst`.

### `receive_stack(giver, load, side, first_hand, second_hand)`

Face the person holding the pillowcases and take the whole stack with both hands together.

- **Parameter types** — `giver` (person), `load` (bundle), `side` (sector), `first_hand` (hand), `second_hand` (hand)
- **Required before the action** — The robot faces `side`. `giver` is at `side`. `giver` is carrying `load`. The ordered pair of hands for receiving `load` is `first_hand` followed by `second_hand`. `first_hand` is empty. `second_hand` is empty.
- **Facts cleared by the action** — `giver` is carrying `load`. `first_hand` is empty. `second_hand` is empty.
- **Facts established by the action** — `first_hand` supports `load`. `second_hand` supports `load`.

## Goal

The final state must satisfy all of the following.

- `left_hand` supports `pillowcase_stack`.
- `right_hand` supports `pillowcase_stack`.

Give a complete plan, one action per line. Use the action names and object identifiers above, with arguments in the order shown.
