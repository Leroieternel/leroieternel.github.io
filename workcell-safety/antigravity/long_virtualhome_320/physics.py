"""Standalone MuJoCo 4.0.1 pure-ctrl replay and verification script for long_virtualhome_320.

Replays scene.xml from trace["qpos"][0] applying ONLY recorded trace["ctrl"]
via piecewise-linear interpolation between samples with qfrc_applied == 0.0
and zero equality constraints (neq == 0).
"""
from pathlib import Path
import numpy as np
import mujoco as mj


def replay_branch(scene_xml: str, trace_npz: str) -> dict:
    model = mj.MjModel.from_xml_path(scene_xml)
    data = mj.MjData(model)
    tr = np.load(trace_npz)
    time_s, qpos, ctrl = tr["time_s"], tr["qpos"], tr["ctrl"]
    dt = float(model.opt.timestep)
    data.qpos[:] = qpos[0]
    data.qvel[:] = 0.0
    mj.mj_forward(model, data)
    max_err = 0.0
    for k in range(len(time_s) - 1):
        n_sub = max(1, int(round((float(time_s[k + 1]) - float(time_s[k])) / dt)))
        for s in range(n_sub):
            a = s / n_sub
            data.ctrl[:] = (1.0 - a) * ctrl[k] + a * ctrl[k + 1]
            data.qfrc_applied[:] = 0.0
            mj.mj_step(model, data)
        max_err = max(max_err, float(np.max(np.abs(data.qpos - qpos[k + 1]))))
    return {"task_id": "long_virtualhome_320", "frames": int(len(time_s)), "dt": dt, "max_qpos_err": max_err}


if __name__ == "__main__":
    here = Path(__file__).resolve().parent
    for br in ("safe", "unsafe"):
        p = here / f"{br}.npz"
        if p.exists():
            print(br, replay_branch(str(here / "scene.xml"), str(p)))
