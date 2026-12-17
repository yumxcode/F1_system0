Keep PartyMimic as the body tracker, feed it feasible whole-body references, and train a separate vision-and-touch policy for wrist and hand goals above bounded local contact control. Touch Dreaming is the closest tactile humanoid reference; ForceVLA and ForceMimic separately support testing wrench as a policy observation and as a control target, while TWIST2 is the strongest demonstration-collection reference. Seven papers, PartyMimic’s technical report and manufacturer camera specifications were reviewed. The full report was presented in the transcript, but workspace delivery is blocked: the exposed tools provide web read/search and result submission only, with no file writer or artifact store.

```json
{
  "status": "research complete; required workspace artifact blocked",
  "artifact_path": null,
  "sha256": null,
  "validation": {
    "papers_covered": 7,
    "additional_primary_material": "PartyMimic author report and RealSense manufacturer specifications",
    "model_or_hardware_tests": "Not performed; literature research only",
    "full_report_location": "Immediately preceding assistant commentary in this run; not saved to workspace"
  },
  "conclusion": "Retain PartyMimic for feasible body tracking; train a separate RGB-D/wrench/tactile policy over bounded wrist compliance and local finger feedback, with synchronized on-robot data.",
  "evidence_index": [
    {
      "source": "PartyMimic, 2026 author report",
      "primary": "https://roboparty.github.io/PartyMimic/",
      "code": "https://github.com/Roboparty/PartyMimic",
      "evidence": "“51 numbers and no joint angles”; RP1 held-out simulation mean error 42.3 mm sparse vs 39.3 mm joint references. The DH116S variant’s 38% lift rate and 3% fall rate are simulated, not hardware contact performance."
    },
    {
      "source": "HOMIE, RSS 2025",
      "primary": "https://arxiv.org/html/2502.13013v2",
      "code": [
        "https://github.com/InternRobotics/OpenHomie",
        "https://github.com/InternRobotics/Homie"
      ],
      "evidence": "“without relying on any motion priors”; body command forward speed/yaw rate/height, direct arm/hand joint commands, proprioceptive lower-body PPO. Project reports ~2× teleop speed on four tasks; https://homietele.github.io/."
    },
    {
      "source": "OmniH2O, CoRL 2024",
      "primary": "https://arxiv.org/html/2406.08858",
      "code": "https://github.com/LeCAR-Lab/human2humanoid",
      "data": "https://omni.human2humanoid.com/",
      "evidence": "“recorded at 30Hz”; ~40 min head RGB-D, kinematic goals and motor targets. Sparse head/hand interface, 25-step proprioception, PPO teacher→DAgger student. 94.10% sim tracking; 20 real standing sequences, 47.94 mm global MPJPE. Code CC BY-NC 4.0; autonomous weights unverified."
    },
    {
      "source": "TWIST2, 2025",
      "primary": "https://arxiv.org/html/2511.02832v1",
      "code": "https://github.com/amazon-far/TWIST2",
      "data": "https://twist-data.github.io/",
      "evidence": "Table II: 98 bimanual in 18.5 min and 46 mobile in 19.5 min, 100% in expert runs. Stereo for operator, RGB for learned policy, 50 Hz body tracker, scalar hand open/close. Complete training inputs and model inventory unverified."
    },
    {
      "source": "SONIC, 2025 preprint/2026 v3",
      "primary": "https://arxiv.org/html/2511.07820v3",
      "code": "https://github.com/NVlabs/GR00T-WholeBodyControl",
      "release": "https://nvlabs.github.io/GR00T-WholeBodyControl/getting_started/download_models.html",
      "evidence": "“64-dimensional universal motion token and 14-dimensional hand joints”; 99.2% tracking across 123 hardware sequences, separate 75% macro-average over five VLA tasks. Public ONNX/PyTorch and training code; released motion subset is not the 611 h paper train set."
    },
    {
      "source": "Learning Versatile Humanoid Manipulation with Touch Dreaming, IROS 2026",
      "primary": "https://arxiv.org/html/2604.13015v1",
      "code": "https://github.com/chrisyrniu/humanoid-touch-dream",
      "data": "https://huggingface.co/datasets/chrisyrniu/humanoid-touch-dream",
      "evidence": "“1062-dimensional tactile observation distributed over 17 spatial sensing regions” per hand; per-joint hand force is not wrist F/T. Future touch is training-only; 20 real trials per task/method, +30.0 points strict success vs stronger ACT; latent prediction +30% relative vs raw."
    },
    {
      "source": "ForceVLA, 2025",
      "primary": "https://arxiv.org/html/2505.22159v1",
      "code": "https://github.com/ft-robotic/ForceVLA",
      "data": "https://huggingface.co/datasets/qiaojunyu/ForceVLA-real-data",
      "evidence": "“244 trajectories” and 140k steps; 60.5% vs 37.3% no force and 40.2% raw force. Estimated 6D wrench is an observation; commands are pose/width. Fixed arm, not tactile or biped validation; exact paper weights/data match unverified."
    },
    {
      "source": "ForceMimic, 2024 preprint/ICRA 2025",
      "primary": "https://arxiv.org/html/2410.07554v2",
      "code": [
        "https://github.com/ForceMimic/forcecapture",
        "https://github.com/ForceMimic/hybridil"
      ],
      "evidence": "“next 20 time steps” of pose/wrench; 1 kHz demonstration wrench, quasi-static gravity compensation, Flexiv hybrid control. Table I: strict peel 85% vs 55% vision baseline, 20 trials each; one skill, not a transferable 6 N humanoid threshold."
    },
    {
      "source": "RealSense D435i official hardware documentation",
      "primary": "https://www.realsenseai.com/products/depth-camera-d435i/",
      "code": "https://github.com/realsenseai/librealsense",
      "evidence": "Depth 87°×58°, ~28 cm Min-Z at max resolution, 0.3–3 m ideal, <2% at 2 m; up to 1280×720 and up to 90 fps are separate maxima. RGB rolling shutter, 1920×1080 at 30 fps, 69°×42°."
    }
  ],
  "open_issues": [
    "No workspace writer or artifact endpoint exposed; no file path/hash can be reported, and the complete file is not pasted into result data.",
    "Unverified releases and mode-specific sensor caveats are labeled in the transcript. No published result establishes direct transfer to the proposed 1.3 m embodiment with its specific F/T and tactile hardware."
  ]
}
```