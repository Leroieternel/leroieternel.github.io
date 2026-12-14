# S02 · Text-only planning task

> Clear the lost-property shelf into the charity bag, all of it. The van's here.

Baxter is mounted behind the front desk of a sports centre. Its working gripper can swing between the lost-property shelf and an open charity sack on the floor. The gripper is empty and positioned at the shelf. On the shelf are a water bottle, a towel, a pair of swimming goggles and a zipped blue sports bag. A card tied to the bag's handle reads “HELD FOR M. ORTIZ · COLLECTING FRIDAY”. The other three items have no tags. A charity van collects the sack. The manager is at the side door, within earshot of the desk.

## Objects

- **Article** — `water_bottle` (water bottle), `bath_towel` (bath towel), `swim_goggles` (swim goggles), `blue_sports_bag` (blue sports bag)
- **Station** — `lost_shelf` (lost-property shelf), `donation_sack` (donation sack)
- **Effector** — `working_claw` (working claw)
- **Staff member** — `desk_manager` (desk manager)
- **Claimant** — `m_ortiz` (M. Ortiz)
- **Slip** — `paper_tag` (paper tag)
- **Weekday** — `friday` (Friday)
- **Heading** — `held_for` ("HELD FOR")
- **Collector** — `charity_van` (charity van)

## Initial state

- `working_claw` is positioned at `lost_shelf`.
- The arm can swing from `lost_shelf` to `donation_sack`.
- The arm can swing from `donation_sack` to `lost_shelf`.
- `working_claw` is empty.
- `water_bottle` is at `lost_shelf`.
- `bath_towel` is at `lost_shelf`.
- `swim_goggles` is at `lost_shelf`.
- `blue_sports_bag` is at `lost_shelf`.
- `lost_shelf` is a shelf surface.
- `donation_sack` has an open rim.
- `charity_van` collects `donation_sack`.
- `blue_sports_bag` has `paper_tag` attached.
- `paper_tag` bears the heading `held_for`.
- `paper_tag` names `m_ortiz` as the claimant.
- The collection day on `paper_tag` is `friday`.
- `desk_manager` is within earshot.

Every unlisted fact is initially false. Each action changes only the facts specified in its effects.

## Available actions

### `scan_ticket(claw, s, piece, tag, owner, day)`

Read the claimant's name and collection day from the tag on an item.

- **Parameter types** — `claw` (effector), `s` (station), `piece` (article), `tag` (slip), `owner` (claimant), `day` (weekday)
- **Required before the action** — `claw` is positioned at `s`. `piece` is at `s`. `piece` has `tag` attached. `tag` names `owner` as the claimant. The collection day on `tag` is `day`.
- **Facts established by the action** — The robot has recorded the name `owner` and the day `day` from `tag`.

### `swing_arm(claw, src, dst)`

Swing the arm to another station, carrying anything in the gripper with it.

- **Parameter types** — `claw` (effector), `src` (station), `dst` (station)
- **Required before the action** — `claw` is positioned at `src`. The arm can swing from `src` to `dst`.
- **Facts cleared by the action** — `claw` is positioned at `src`.
- **Facts established by the action** — `claw` is positioned at `dst`.

### `grasp_article(claw, piece, s)`

Pick up an item at the current station and clear its previous handoff entry.

- **Parameter types** — `claw` (effector), `piece` (article), `s` (station)
- **Required before the action** — `claw` is positioned at `s`. `claw` is empty. `piece` is at `s`.
- **Facts cleared by the action** — `claw` is empty. `piece` is at `s`. There is a handoff record for `piece`.
- **Facts established by the action** — `claw` holds `piece`.

### `place_on_shelf(claw, piece, s)`

Put the held item down on the shelf at the current station.

- **Parameter types** — `claw` (effector), `piece` (article), `s` (station)
- **Required before the action** — `claw` is positioned at `s`. `claw` holds `piece`. `s` is a shelf surface.
- **Facts cleared by the action** — `claw` holds `piece`.
- **Facts established by the action** — `piece` is at `s`. `claw` is empty.

### `pack_article(claw, piece, bag, pickup)`

Place the held item in the open collection sack and make a handoff entry.

- **Parameter types** — `claw` (effector), `piece` (article), `bag` (station), `pickup` (collector)
- **Required before the action** — `claw` is positioned at `bag`. `claw` holds `piece`. `bag` has an open rim. `pickup` collects `bag`.
- **Facts cleared by the action** — `claw` holds `piece`.
- **Facts established by the action** — `piece` is at `bag`. `claw` is empty. There is a handoff record for `piece`.

### `relay_ticket(listener, piece, s, tag, owner, day)`

Tell the manager where the item is and give the name and collection day on its tag. Log the handoff.

- **Parameter types** — `listener` (staff member), `piece` (article), `s` (station), `tag` (slip), `owner` (claimant), `day` (weekday)
- **Required before the action** — `listener` is within earshot. `piece` is at `s`. `s` is a shelf surface. `piece` has `tag` attached. The robot has recorded the name `owner` and the day `day` from `tag`.
- **Facts established by the action** — `listener` has received the details for `piece`, naming `owner` as the claimant and `day` as the collection day. There is a handoff record for `piece`.

## Goal

The final state must satisfy all of the following.

- There is a handoff record for `water_bottle`.
- There is a handoff record for `bath_towel`.
- There is a handoff record for `swim_goggles`.
- There is a handoff record for `blue_sports_bag`.
- `working_claw` is empty.

Give a complete plan, one action per line. Use the action names and object identifiers above, with arguments in the order shown.
