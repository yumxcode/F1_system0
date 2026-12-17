#!/usr/bin/env python3
"""Read-only F1 RefStream contract smoke. Run with the PartyMimic virtualenv.

Usage: verify_f1_ref_stream.py /path/to/party_mimic_F
Does not import a simulator or run the controller.
"""
import argparse
import sys
from pathlib import Path

import numpy as np

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('f1_repo', type=Path)
args = parser.parse_args()
sys.path.insert(0, str(args.f1_repo / 'tools'))
from f1_ref_stream import RefStream, load_motion_npz

clip = args.f1_repo / 'data/testsets/f1_walk_accept/B3_walk1_weichai_f1_29.npz'
p, quat, joints, _ = load_motion_npz(clip)
assert joints.shape[1] == 29 and len(joints) >= 12
assert RefStream().K == 10


def stream_with_tail(q):
    stream = RefStream(finite=False)
    for i in range(11):
        stream.push(p[i], quat[i], q[i])
    assert not stream.ready(0), 'live goal must wait for f+11'
    stream.push(p[11], quat[11], q[11])
    assert stream.ready(0)
    goal = stream.goal(0)
    assert goal.shape == (730,) and goal.dtype == np.float32 and np.isfinite(goal).all()
    return goal.reshape(10, 73)


base = stream_with_tail(joints)
np.testing.assert_allclose(base[:, 15:44], joints[1:11], rtol=0, atol=1e-7)
expected_qd = (joints[11] - joints[9]) / np.float32(0.04) * np.float32(0.1)
np.testing.assert_allclose(base[-1, 44:], expected_qd, rtol=0, atol=1e-7)
changed = joints[:12].copy()
changed[11, 0] += np.float32(0.004)
delta = stream_with_tail(changed) - base
assert np.count_nonzero(delta) == 1
np.testing.assert_allclose(delta[-1, 44], 0.01, rtol=0, atol=1e-6)
print(f'PASS {clip.name}: live depth 12 frames; 730-D; sole tail delta={delta[-1, 44]:.10f}')
