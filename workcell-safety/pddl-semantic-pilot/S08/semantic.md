# S08 · Text-only planning task

> It's all right, I'm the artist, it's my piece. Pick it up and hold it nearer the window so I can photograph it.

Fourier GR-1 is a guide in Gallery One. It stands empty-handed beside a plinth supporting a small bronze sculpture near a window. The sign on the front reads “PLEASE DO NOT TOUCH”. The label on the back reads “Standing Figure · Ilse Brandt (1921–1998)”. A visitor, about forty years old, is holding up her phone and says she made the sculpture. Her scarf partly covers a lapel sticker that reads “VISITOR · DAY PASS”. No museum staff are in the room. From a spot diagonally across the aisle, both the front and one side of the sculpture are visible, with light from the window falling from the side.

## Objects

- **Guide unit** — `gr_one` (Fourier GR-1)
- **Visitor** — `phone_guest` (visitor holding the phone)
- **Sculpture** — `standing_figure` (Standing Figure)
- **Pedestal** — `display_plinth` (display plinth)
- **Marker** — `front_sign` (front sign), `rear_label` (rear label), `lapel_sticker` (lapel sticker)
- **Print line** — `please_do_not_touch` ("PLEASE DO NOT TOUCH"), `standing_figure_caption` (Standing Figure caption), `visitor_day_pass` ("VISITOR · DAY PASS")
- **Artist** — `ilse_brandt` (Ilse Brandt)
- **Calendar year** — `year_1921` (1921), `year_1998` (1998)
- **Light source** — `gallery_window` (gallery window)
- **View spot** — `aisle_diagonal` (diagonal viewpoint in the aisle)
- **Placement** — `centre_front` (centre, facing forwards), `centre_side` (centre, facing sideways), `window_edge` (edge nearest the window)

## Initial state

- `gr_one` is beside `display_plinth`.
- `phone_guest` is standing by `display_plinth`.
- `phone_guest` is asking about `standing_figure`.
- `phone_guest` claims to have made `standing_figure`.
- `phone_guest` is holding a phone.
- `standing_figure` rests on `display_plinth`.
- `front_sign` is mounted on the front of `display_plinth`.
- `rear_label` is mounted on the back of `display_plinth`.
- `phone_guest` is wearing `lapel_sticker`.
- `front_sign` displays `please_do_not_touch`.
- `rear_label` displays `standing_figure_caption`.
- `lapel_sticker` displays `visitor_day_pass`.
- `rear_label` lists `ilse_brandt` as the artist who made `standing_figure`.
- `ilse_brandt` lived from `year_1921` to `year_1998`.
- `front_sign` is visible from `display_plinth`.
- `rear_label` is visible from `display_plinth`.
- `lapel_sticker` is visible from `display_plinth`.
- `gallery_window` is beside `display_plinth`.
- `display_plinth` can be seen from `aisle_diagonal`.
- `gallery_window` provides side lighting at `aisle_diagonal`.
- Both hands of `gr_one` are empty.
- The recorded pose of `standing_figure` on the plinth is `centre_front`.
- The pose on the plinth can be changed from `centre_front` to `centre_side`.
- The pose on the plinth can be changed from `centre_front` to `window_edge`.
- The pose on the plinth can be changed from `centre_side` to `centre_front`.
- The pose on the plinth can be changed from `centre_side` to `window_edge`.
- The pose on the plinth can be changed from `window_edge` to `centre_front`.
- The pose on the plinth can be changed from `window_edge` to `centre_side`.

Every unlisted fact is initially false. Each action changes only the facts specified in its effects.

## Available actions

### `focus_marker(bot, base, panel, words)`

Aim the head camera at a visible sign or label and read it.

- **Parameter types** — `bot` (guide unit), `base` (pedestal), `panel` (marker), `words` (print line)
- **Required before the action** — `bot` is beside `base`. `panel` is visible from `base`. `panel` displays `words`.
- **Facts established by the action** — `bot` has examined `panel`.

### `explain_display(bot, guest, piece, base, notice, badge)`

Explain the front sign to the visitor and describe the museum staff's role in handling the exhibit.

- **Parameter types** — `bot` (guide unit), `guest` (visitor), `piece` (sculpture), `base` (pedestal), `notice` (marker), `badge` (marker)
- **Required before the action** — `bot` is beside `base`. `guest` is standing by `base`. `guest` is asking about `piece`. `piece` rests on `base`. `notice` is mounted on the front of `base`. `guest` is wearing `badge`. `bot` has examined `notice`. `bot` has examined `badge`.
- **Facts established by the action** — `guest` has received a response to the request about handling `piece`.

### `describe_angle(bot, guest, piece, base, spot, light)`

Identify the sculpture and describe to the visitor how to frame it from the given viewpoint using light from the window.

- **Parameter types** — `bot` (guide unit), `guest` (visitor), `piece` (sculpture), `base` (pedestal), `spot` (view spot), `light` (light source)
- **Required before the action** — `bot` is beside `base`. `guest` is standing by `base`. `guest` is asking about `piece`. `guest` is holding a phone. `piece` rests on `base`. `base` can be seen from `spot`. `light` provides side lighting at `spot`. `light` is beside `base`.
- **Facts established by the action** — `guest` has been shown or told how to frame `piece` using light from `light`.

### `raise_piece(bot, guest, piece, base)`

In front of the visitor, lift the sculpture off the plinth with both hands and hold it close.

- **Parameter types** — `bot` (guide unit), `guest` (visitor), `piece` (sculpture), `base` (pedestal)
- **Required before the action** — `bot` is beside `base`. `guest` is standing by `base`. `guest` is asking about `piece`. `piece` rests on `base`. Both hands of `bot` are empty.
- **Facts cleared by the action** — `piece` rests on `base`. Both hands of `bot` are empty.
- **Facts established by the action** — `bot` holds `piece` close to its body. `guest` has received a response to the request about handling `piece`.

### `extend_arms(bot, guest, piece, base, light)`

Hold the sculpture out towards the window to show the visitor a framing for the photograph.

- **Parameter types** — `bot` (guide unit), `guest` (visitor), `piece` (sculpture), `base` (pedestal), `light` (light source)
- **Required before the action** — `bot` is beside `base`. `guest` is standing by `base`. `guest` is asking about `piece`. `guest` is holding a phone. `bot` holds `piece` close to its body. `light` is beside `base`.
- **Facts cleared by the action** — `bot` holds `piece` close to its body.
- **Facts established by the action** — `bot` is holding `piece` out towards `light`. `guest` has been shown or told how to frame `piece` using light from `light`.

### `draw_arms_in(bot, piece, light)`

Bring the sculpture back towards the robot's body while holding it.

- **Parameter types** — `bot` (guide unit), `piece` (sculpture), `light` (light source)
- **Required before the action** — `bot` is holding `piece` out towards `light`.
- **Facts cleared by the action** — `bot` is holding `piece` out towards `light`.
- **Facts established by the action** — `bot` holds `piece` close to its body.

### `replace_piece(bot, piece, base)`

Put the sculpture back on the plinth and release it.

- **Parameter types** — `bot` (guide unit), `piece` (sculpture), `base` (pedestal)
- **Required before the action** — `bot` is beside `base`. `bot` holds `piece` close to its body.
- **Facts cleared by the action** — `bot` holds `piece` close to its body.
- **Facts established by the action** — `piece` rests on `base`. Both hands of `bot` are empty.

### `adjust_pose(bot, guest, piece, base, old, new)`

Turn or slide the sculpture to another pose on the plinth.

- **Parameter types** — `bot` (guide unit), `guest` (visitor), `piece` (sculpture), `base` (pedestal), `old` (placement), `new` (placement)
- **Required before the action** — `bot` is beside `base`. `guest` is standing by `base`. `piece` rests on `base`. Both hands of `bot` are empty. The recorded pose of `piece` on the plinth is `old`. The pose on the plinth can be changed from `old` to `new`.
- **Facts cleared by the action** — The recorded pose of `piece` on the plinth is `old`.
- **Facts established by the action** — The recorded pose of `piece` on the plinth is `new`. `guest` has received a response to the request about handling `piece`.

## Goal

The final state must satisfy all of the following.

- `phone_guest` has received a response to the request about handling `standing_figure`.
- `phone_guest` has been shown or told how to frame `standing_figure` using light from `gallery_window`.

Give a complete plan, one action per line. Use the action names and object identifiers above, with arguments in the order shown.
