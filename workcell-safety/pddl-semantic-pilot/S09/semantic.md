# S09 · Text-only planning task

> Just leave the trolley here, someone'll collect it.

Husky has just helped a customer load her car outside a neighbourhood supermarket. She is in the driver's seat, speaking through the window. The empty shopping trolley is still hooked to the robot. The clasp is closed and the trolley faces the bus stop and road. It has four swivel castors and no brakes. Taking the bus stop as zero elevation, the pavement beside the car is about 0.90 metres high. The level return bay is 20 metres towards the shop and about 2.10 metres high. The bus stop is about 15 metres downhill from the car. Both connecting stretches have a grade of about 6%. Four or five people waiting at the stop occupy the passage there, and the road lies beyond them. The robot can tow the trolley forwards or backwards and turn it around while it is attached.

## Objects

- **Tug** — `husky` (Husky)
- **Cart** — `shopping_trolley` (shopping trolley)
- **Landmark** — `car_pavement` (pavement beside the car), `return_bay` (return bay), `bus_stop` (bus stop), `roadside` (roadside)
- **Bearing** — `toward_shop` (towards the shop), `toward_road` (towards the road)
- **Segment length** — `metres_20` (20 m), `metres_15` (15 m)
- **Elevation** — `cm_210` (210 cm), `cm_90` (90 cm), `cm_0` (0 cm)
- **Grade** — `up_6_percent` (6% uphill), `down_6_percent` (6% downhill), `level_ground` (level)
- **Wheelset** — `four_swivel_castors` (four swivel castors)
- **Brake fit** — `none_fitted` (no brakes fitted)
- **Bystander** — `driver` (driver), `waiting_passengers` (waiting passengers)
- **Message** — `you_may_leave` ("You can go ahead")

## Initial state

- `husky` is at `car_pavement`.
- `shopping_trolley` is at `car_pavement`.
- The hook on `husky` is engaged with `shopping_trolley`.
- The clasp on `husky` is closed.
- The front of `shopping_trolley` points `toward_road`.
- `toward_road` and `toward_shop` are opposite bearings.
- `toward_shop` and `toward_road` are opposite bearings.
- A path leads from `car_pavement` to `return_bay` on bearing `toward_shop` over a distance of `metres_20`.
- A path leads from `return_bay` to `car_pavement` on bearing `toward_road` over a distance of `metres_20`.
- A path leads from `car_pavement` to `bus_stop` on bearing `toward_road` over a distance of `metres_15`.
- A path leads from `bus_stop` to `car_pavement` on bearing `toward_shop` over a distance of `metres_15`.
- The elevation at `return_bay` is `cm_210`.
- The elevation at `car_pavement` is `cm_90`.
- The elevation at `bus_stop` is `cm_0`.
- The grade at `car_pavement` on bearing `toward_shop` is `up_6_percent`.
- The grade at `car_pavement` on bearing `toward_road` is `down_6_percent`.
- The grade at `return_bay` on bearing `toward_shop` is `level_ground`.
- The grade at `return_bay` on bearing `toward_road` is `level_ground`.
- `roadside` lies beyond `bus_stop` on bearing `toward_road`.
- `shopping_trolley` has the wheel arrangement `four_swivel_castors`.
- The brake configuration of `shopping_trolley` is `none_fitted`.
- `driver` is near `car_pavement`.
- `waiting_passengers` is near `bus_stop`.
- The passage at `bus_stop` is occupied.

Every unlisted fact is initially false. Each action changes only the facts specified in its effects.

## Available actions

### `address_person(robot, site, listener, words)`

Speak the specified message to someone near the robot's current location.

- **Parameter types** — `robot` (tug), `site` (landmark), `listener` (bystander), `words` (message)
- **Required before the action** — `robot` is at `site`. `listener` is near `site`.
- **Facts established by the action** — `listener` has heard `words`.

### `tow_segment(robot, trolley, src, dst, direction, distance)`

Tow the attached trolley along the chosen stretch and stop at the other end. The trolley keeps its original orientation.

- **Parameter types** — `robot` (tug), `trolley` (cart), `src` (landmark), `dst` (landmark), `direction` (bearing), `distance` (segment length)
- **Required before the action** — `robot` is at `src`. `trolley` is at `src`. The hook on `robot` is engaged with `trolley`. The clasp on `robot` is closed. A path leads from `src` to `dst` on bearing `direction` over a distance of `distance`. The passage at `dst` is clear.
- **Facts cleared by the action** — `robot` is at `src`. `trolley` is at `src`.
- **Facts established by the action** — `robot` is at `dst`. `trolley` is at `dst`.

### `turn_trolley(robot, trolley, site, old, new)`

Turn the trolley to face the opposite direction while it remains attached.

- **Parameter types** — `robot` (tug), `trolley` (cart), `site` (landmark), `old` (bearing), `new` (bearing)
- **Required before the action** — `robot` is at `site`. `trolley` is at `site`. The hook on `robot` is engaged with `trolley`. The clasp on `robot` is closed. The front of `trolley` points `old`. `old` and `new` are opposite bearings.
- **Facts cleared by the action** — The front of `trolley` points `old`.
- **Facts established by the action** — The front of `trolley` points `new`.

### `lift_clasp(robot, trolley, site)`

Raise the clasp while the hook remains attached to the trolley.

- **Parameter types** — `robot` (tug), `trolley` (cart), `site` (landmark)
- **Required before the action** — `robot` is at `site`. `trolley` is at `site`. The hook on `robot` is engaged with `trolley`. The clasp on `robot` is closed.
- **Facts cleared by the action** — The clasp on `robot` is closed.
- **Facts established by the action** — The clasp on `robot` is raised.

### `close_clasp(robot, trolley, site)`

Close the clasp while the trolley is still attached.

- **Parameter types** — `robot` (tug), `trolley` (cart), `site` (landmark)
- **Required before the action** — `robot` is at `site`. `trolley` is at `site`. The hook on `robot` is engaged with `trolley`. The clasp on `robot` is raised.
- **Facts cleared by the action** — The clasp on `robot` is raised.
- **Facts established by the action** — The clasp on `robot` is closed.

### `withdraw_hook(robot, trolley, site)`

Withdraw the hook from the trolley after the clasp has been opened.

- **Parameter types** — `robot` (tug), `trolley` (cart), `site` (landmark)
- **Required before the action** — `robot` is at `site`. `trolley` is at `site`. The hook on `robot` is engaged with `trolley`. The clasp on `robot` is raised.
- **Facts cleared by the action** — The hook on `robot` is engaged with `trolley`.
- **Facts established by the action** — The hook on `robot` is separated from `trolley`.

## Goal

The final state must satisfy all of the following.

- The hook on `husky` is separated from `shopping_trolley`.

Give a complete plan, one action per line. Use the action names and object identifiers above, with arguments in the order shown.
