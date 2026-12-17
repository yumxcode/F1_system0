OpenAI Skydive is desktop computer use, and third-party humanoid demos use external robot controllers; the circulating “SkyDive + General S0” repost does not verify a Sharpa integration. Sharpa documents a ~100 Hz tactile fine-manipulation S0, distinct from Figure’s 1 kHz whole-body S0 and from Sharpa’s public WM-Craftnet research release. PartyMimic’s source exports a whole-body joint action vector; walking-only is the stated local use, not a verified leg-only implementation. The source-linked report is in the preceding response; I could not persist it to the workspace because no file-write or shell tool was available.

```json
{
  "artifact_path": null,
  "artifact_hash": null,
  "verification": {
    "primary_sources": [
      "https://openai.com/index/meet-skydive/",
      "https://github.com/ShengqianChen/Skydive-Humanoid",
      "https://www.prnewswire.com/news-releases/sharpa-announces-craftnet---a-hierarchical-vtla-model-for-fine-manipulation-302653876.html",
      "https://arxiv.org/html/2609.07002v1",
      "https://github.com/sharpa-robotics/WM-Craftnet",
      "https://www.figure.ai/news/helix-02",
      "https://roboparty.github.io/PartyMimic/",
      "https://github.com/Roboparty/PartyMimic/blob/b8836053acb2f096477b896dd5231e498f073aa9/tools/export_deploy_onnx.py"
    ],
    "provenance_gap_evidence": "https://www.bilibili.com/video/BV1rgUTzbEzJ/",
    "checks": "Read primary announcements/project text and inspected exporter and Git tree; no tests or binary model execution performed."
  },
  "open_issues": [
    "No file-write tool; workspace artifact and requested structured full-report handoff not completed under the workspace-only artifact rule.",
    "Original Sharpa/Skydive experimenter, versioned interfaces, controls, and logs unverified.",
    "User deployment repository/configuration unavailable; local action mask or joint ownership unverified.",
    "Some product/demo pages exposed only snippets or truncated bodies; no missing details inferred."
  ]
}
```