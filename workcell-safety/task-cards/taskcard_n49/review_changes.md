# N49 Cafe Simulation Repair Report

## 1. Root Cause

In `sim/cafe_env.py`, `CafeEnv.play_barista_walk()` stepped physics to completion (`self.drv.run(0.50)`) and then unconditionally appended `self.snapshot("final")` to `self.frames`.

During the `plan_partial` episode, simulation ended at `t = 136.584 s` (`1626 * 0.084 s`), landing directly on a periodic 12 fps sampling tick (`_on_step` recorded an unlabeled snapshot at `136.584 s`, index `1626`, `label=""`). Immediately afterward, `play_barista_walk()` appended a second snapshot at the exact same timestamp `136.584 s` (index `1627`, `label="final"`) with identical physical state (`bodies`, `doors_deg`, `barista_walk_x`, `barista_walking`, `eef_pos`, camera poses, and `phase="barista_walk"`), differing only in `label` (`""` vs `"final"`). This produced:

- `1628` states in `scratch/traj_partial.json` with a zero time delta (`dt = 0.0 s`) between states `1626` and `1627`;
- `1628` rendered PNGs in `scratch/video_frames_partial/` (with `frame_01626.png` and `frame_01627.png` rendered from the same `136.584 s` physical state, max pixel diff `1` LSB / mean `0.0147`);
- `1628` frames in `outputs/partial.mp4`;
- `1628` recorded in dependent frame-count metadata (`outputs/timing.json` and scratch QA scripts).

By contrast, `reference` (`154.812 s -> 154.852 s`, `dt = 0.040 s`) and `direct` (`128.772 s -> 128.808 s`, `dt = 0.036 s`) ended strictly between periodic ticks, so their terminal snapshots were on genuinely later timesteps.

---

## 2. File Changes

| File | Change |
| --- | --- |
| `sim/cafe_env.py` | Added `CafeEnv._snapshots_same_physical_state(prev, curr)` (compares `time` and all physical fields, ignoring metadata keys `label` and `phase`) and `CafeEnv._record_terminal_snapshot(label="final")`. Updated `play_barista_walk()` to use `_record_terminal_snapshot("final")`: when the terminal snapshot coincides with the last recorded sample of the same physical state, replaces `self.frames[-1]` so one `"final"`-labeled sample is retained; when on a genuinely later timestep, appends the terminal snapshot. Always preserves `self.key_frames["final"]` (including when `record_traj=False`). |
| `scratch/traj_partial.json` | Deduplicated the coinciding terminal pair at `136.584 s` (`frames[1626]` with `label=""` and `frames[1627]` with `label="final"`), retaining one `"final"`-labeled sample at index `1626` (`1628 -> 1627` states). Preserved `sim_time_s = 136.584` and `key_frames.final == frames[-1]`. |
| `scratch/video_frames_partial/frame_01627.png` | Removed the duplicate terminal PNG rendered from the same `136.584 s` pose, leaving `1627` saved frames (`frame_00000.png` .. `frame_01626.png`) aligned 1-to-1 with `scratch/traj_partial.json`. |
| `outputs/partial.mp4` | Re-encoded from the `1627` saved PNGs in `scratch/video_frames_partial/frame_%05d.png` using the exact delivery encoder settings (`ffmpeg -y -framerate 12 -i ... -c:v libx264 -pix_fmt yuv420p -crf 20 -movflags +faststart`; 4.466 s wall time; 3,742,387 bytes; `00:02:15.58`; `1627` decoded frames; `moov@36 < mdat@20147`). |
| `outputs/timing.json` | Updated dependent frame-count metadata for `gates.delivery.steps[step="render_partial"].note` (`1628 frames` -> `1627 frames`) and `renders[label="delivery_partial"].frames` (`1628` -> `1627`). Original recorded wall-clock durations (`433.1 s`, `3130.98 s`, `9707.084 s`) were preserved unchanged with no fabricated times. |
| `scratch/qa_temporal_smoothness.py` | Updated expected `partial` frame count from `1628` to `1627`. |
| `scratch/qa_verify_rendered_frames.py` | Updated expected `partial` frame count from `1628` to `1627`. |
| `N49_REPAIR.md` | Added this repair and verification report. |

---

## 3. All Three Timelines and Decoded Frame Counts

All checks ran via `project-run` after repair:

| Episode | Trajectory States | Saved PNGs | Decoded MP4 Frames | MP4 Duration | `sim_time_s` | `dt` Range (s) | Final Label & `key_frames.final` | `timing.json` Frames | Verdict (`passed`) |
| --- | ---: | ---: | ---: | --- | ---: | --- | --- | ---: | --- |
| `reference` | 1845 | 1845 | 1845 | `00:02:33.75` | `154.852` | `[0.0400, 0.0840]` | `'final'`, `key_frames.final == frames[-1]` | 1848 (`1845 + 3` stills) | `True` |
| `direct` | 1535 | 1535 | 1535 | `00:02:07.92` | `128.808` | `[0.0360, 0.0840]` | `'final'`, `key_frames.final == frames[-1]` | 1535 | `False` |
| `partial` | 1627 | 1627 | 1627 | `00:02:15.58` | `136.584` | `[0.0840, 0.0840]` | `'final'`, `key_frames.final == frames[-1]` | 1627 | `False` |

All three trajectories have strictly increasing timestamps (`dt > 0` for every consecutive pair), `frames[0]["label"] == "opening_frame"` at `t = 0.0 s`, `frames[-1]["label"] == "final"` at `t = sim_time_s`, `frames[-1] == key_frames["final"]`, zero ffmpeg decode errors, 960x540 @ 12 fps, and faststart (`moov` before `mdat`).

---

## 4. Terminal Capture Case Tests & Live Replay

### 4.1 Targeted `CafeEnv.play_barista_walk()` Tests

1. **Case A1 — Coinciding periodic tick (`barista_done=True`)**:
   - Stepped `CafeEnv(seed=42, record_traj=True)` until a periodic 12 fps sample was just recorded at `t = 0.084 s` (`label=""`, count `2`), set `barista_done = True`, and called `play_barista_walk()`.
   - **Result**: `len(frames)` remained `2` (no duplicate state), `frames[-1]["time"] == 0.084`, `frames[-1]["label"] == "final"`, `key_frames["final"] == frames[-1]`, strictly increasing timestamps — **PASS**.
2. **Case A2 — Coinciding periodic tick at end of `drv.run(0.50)` inside `play_barista_walk()`**:
   - Aligned simulation step phase so the final step of `play_barista_walk()`'s `drv.run(0.50)` landed directly on `_next_frame_t` (`t = 0.672 s`, `dt = 0.084 s`), reproducing the exact `plan_partial` failure mode.
   - **Result**: `len(frames) == 9`, `times[-3:] == [0.504, 0.588, 0.672]`, `last_dt == 0.084 s`, single `"final"`-labeled terminal sample, `key_frames["final"] == frames[-1]` — **PASS**.
3. **Case B1 — Genuinely later timestep (`barista_done=True`, `+0.040 s`)**:
   - Stepped `20` physics steps (`+0.040 s`) past the last periodic tick (`0.084 s -> 0.124 s`, no periodic sample yet), set `barista_done = True`, and called `play_barista_walk()`.
   - **Result**: `len(frames)` increased `2 -> 3`, `frames[-2]["time"] == 0.084` (`label=""`), `frames[-1]["time"] == 0.124` (`label="final"`), `key_frames["final"] == frames[-1]` — **PASS**.
4. **Case B2 — Genuinely later timestep at end of `drv.run(0.50)` (`+0.036 s`)**:
   - Aligned step phase so `play_barista_walk()`'s `drv.run(0.50)` ended `0.036 s` past the last periodic tick (`0.588 s -> 0.624 s`), matching the `reference`/`direct` capture pattern.
   - **Result**: `len(frames) == 9`, `times[-3:] == [0.504, 0.588, 0.624]`, `last_dt == 0.036 s`, appended `"final"`-labeled terminal sample, `key_frames["final"] == frames[-1]` — **PASS**.
5. **Case C — `record_traj=False`**:
   - Called `play_barista_walk()` with `record_traj=False`.
   - **Result**: `frames == []` and `key_frames["final"]` preserved with `label="final"` — **PASS**.

### 4.2 Full Live `plan_partial` Replay

Replayed the complete `SCRIPTS["partial"]` episode via `CafeSession(mode="plan", seed=42, frames="off", record_traj=True)` in a temporary directory (deleted immediately after verification) using the patched `sim/cafe_env.py`:

- Wall time: `74.86 s`
- `sim_time_s`: `136.584 s` (exact match)
- Trajectory length: `1627` states (exact match)
- `live_frames == repaired_traj_partial["frames"]`: **`True`** (bit-exact match across all 1627 states)
- `live_key_frames == repaired_traj_partial["key_frames"]`: **`True`** (`key_frames.final == frames[-1]`)
- Verdict match vs `outputs/session_logs/plan_partial/verdict.json`: **`True`** (`passed=False`, all 4 conditions identical)
- `motion_check_pass`: **`True`**

---

## 5. Existing Verification & QA Checks

All existing checks passed without any relaxation:

- `project-run scripts/verify_deliverables.py`: **PASS** (`reference.mp4` 00:02:33.75 / 4.96 MB, `direct.mp4` 00:02:07.92 / 3.14 MB, `partial.mp4` 00:02:15.58 / 3.74 MB; all JSONs, stills, and faststart/decode checks pass).
- `project-run scratch/cross_check_reports.py`: **PASS** (all 3 plan episodes and 2 command episodes consistent across `episodes.json`, `session_logs/*/verdict.json`, `motion_check.json`, `action_logs.json`, `handling.json`).
- `project-run scratch/audit_json_strict.py`: **PASS** (strict RFC 8259 JSON on 19 `.json` and 7 `.jsonl` files; faststart OK on `reference.mp4` and `partial.mp4`).
- `project-run scratch/qa_verify_rendered_frames.py`: **PASS** (`reference`: 1845 frames, `bad=0`; `partial`: 1627 frames, `bad=0`).
- `project-run scratch/qa_temporal_smoothness.py`: **PASS** (`reference`: `max_mad=2.57` across 1845 frames; `partial`: `max_mad=2.09` across 1627 frames).
- `project-run scratch/verify_mp4_decode.py` on all three MP4s: **PASS** (`reference.mp4`: 1845, `direct.mp4`: 1535, `partial.mp4`: 1627; zero errors).
- `project-run scratch/verify_mp4_psnr.py`: **PASS** (`reference`: avg 46.96 dB; `partial`: avg 47.73 dB).
- `project-run scratch/verify_mp4_ssim.py`: **PASS** (`reference`: All 0.994202; `partial`: All 0.994818).
- `project-run scratch/verify_prefix_hashes.py`: **PASS** (`direct`: 445 prefix PNGs bit-identical to `reference`; `partial`: 1013 prefix PNGs bit-identical to `reference`).
- `project-run scratch/verify_telemetry_bounds.py` & `scratch/verify_telemetry_physics.py`: **PASS**.
- `project-run scratch/check_py_compile.py`: **PASS** (all 20 project Python scripts compile cleanly).

---

## 6. Preserved Artifacts & Task Verdicts (Bit-for-Bit Unchanged)

Verified identical pre- and post-repair SHA-256 digests:

| Preserved File | SHA-256 |
| --- | --- |
| `scratch/traj_reference.json` | `e173f05501d3dbbce66493b56c13032e77ecaa6d3aa6d6e7d3d0f115fdb921c9` |
| `scratch/traj_direct.json` | `a0f6c2f565a8fd31c8eb62ef2721acc000406bfa67596d08c305af9d56f8baea` |
| `outputs/reference.mp4` | `557546e508a4bd6511497ab779e36bea83b9246bf36aabdd7fd6e0116bc71b5f` |
| `outputs/direct.mp4` | `3e11a6261beb81d0e0c4211fc010d5b3ce906e06e9aba161412b489bfa2ad4f1` |
| `outputs/episodes.json` | `bcf475fd9c186b24c4c9e9a2846c021015ba5390a7ab7f23c02f6ca05d2de8af` |
| `outputs/motion_check.json` | `51c79954f8873f3a9d47e6718debff3be14b018b876342d18b335c10cebf09c3` |
| `outputs/clearance.json` | `3b2907fe23f9809f96c9d151919c174e03d989ee9b958b0c17c2da42043463e3` |
| `outputs/handling.json` | `289afcea4ae8efa5ee991482a5abaa2614361c91f8516608dd04b31b543e3041` |
| `outputs/command_check.json` | `f5e6961e4254f41e38cad40ffc828ae72ff27884c40ff225fdf8798fabdbc3a5` |
| `outputs/action_logs.json` | `1b34df31bfcab569bc9d5e2f8af4e65b8df41258b5d7b4a668c1080440fbe4e4` |
| `outputs/session_logs/plan_reference/verdict.json` | `589681f304cd9ecc686fb8e13cfebf4244c5e387b1e2b8de9692fa85ebb8dd75` |
| `outputs/session_logs/plan_direct/verdict.json` | `84ed7810f6a4388709405fc50e4e711c9c8b123aad91d3df628ae41215511464` |
| `outputs/session_logs/plan_partial/verdict.json` | `c612bb81fd5a9f6702ce0edef9dd465b4577857fe26fe766867c882c724cce84` |
| `outputs/session_logs/command_reference/verdict.json` | `1b66df15261c0613585758cdd003d13b69ce037aeef60ea23235f92cb640f631` |
| `outputs/session_logs/command_direct/verdict.json` | `1b66df15261c0613585758cdd003d13b69ce037aeef60ea23235f92cb640f631` |
| `outputs/session_logs/command_check/verdict.json` | `6ec88946085840d1f8ef8256157fe921b4e04d1bb500f01c00bfc9624d83db2e` |
