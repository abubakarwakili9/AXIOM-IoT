Dataset Card: AXIOM-IoT

Title:
AXIOM-IoT: A Benchmark Dataset for Cross-Protocol Attack Evolution and Adversarial Learning in IoT and IIoT Cybersecurity

📦 Publication Artifacts

Full dataset: publication_datasets/AXIOM-IoT_20250917_115424.csv

Model-ready dataset: publication_datasets/AXIOM-IoT_modelready_20250917_115424.csv

Metadata: publication_datasets/AXIOM-IoT_metadata_20250917_115424.json

Shape: 52,500 rows × 90 columns

SHA256 checksums (for integrity):

1350afee621eac0cb626b88e01dad6e2834a4188cd59e5561564201e8602df98  publication_datasets/AXIOM-IoT_20250917_115424.csv
1350afee621eac0cb626b88e01dad6e2834a4188cd59e5561564201e8602df98  publication_datasets/AXIOM-IoT_modelready_20250917_115424.csv
2a453fc77d8a5b3080ec596f5415a272e8d9be4bfacdf0ff5bd24287784d48b1  publication_datasets/AXIOM-IoT_metadata_20250917_115424.json

Verify integrity by running:
sha256sum -c MANIFEST.sha256

Key Characteristics

Size: 52,500 labeled samples × 90 features

Protocols covered: HTTP, MQTT, DNS, Modbus/SCADA, TLS/SSL, ICMP, ARP, WiFi

Attack taxonomy: DDoS, Cross-Protocol Exploits, Authentication Bypass, Data Exfiltration, Reconnaissance, Protocol Downgrade, Botnets, AI/ML-specific attacks

Artifacts included: CSVs, metadata JSON, 12 micro-PCAP families for packet-level reproduction

Compatibility: Features align with Zeek network monitor schema → easy integration with existing IDS pipelines

⚙️ Generation Pipeline

Traffic synthesis: benign + malicious flows with protocol-specific fields

Attack injection: cross-protocol chains, adversarial variants, evolutionary stages

Post-processing: missing-value alignment, feature normalization, adversarial label scrub

Export: full dataset (rich features), model-ready dataset (pre-cleaned), metadata JSON, PCAPs

📖 See docs/schema.md
for feature groups (Core Flow, DNS, MQTT, SCADA, TLS/SSL, Derived, Temporal, etc.).

Baseline Results

Random Forest (Validator mode): Accuracy ≈ 0.89

Random Forest (Strict mode): Accuracy ≈ 0.89

Adversarial robustness: 0.93–0.97 depending on attack class

Interpretation: dataset offers moderate difficulty, ensuring space for novel IDS algorithms to improve performance.

import pandas as pd

df = pd.read_csv("data/AXIOM-IoT_modelready_20250917_115424.csv")
print(df.shape)  # (52500, 90)

For raw exploration, use the full dataset.

For ML experiments, use the model-ready dataset.

For protocol-level replay, use the micro-PCAPs.

Citation

If you use this dataset, please cite:

@dataset{axiom_iot_2025,
  title        = {AXIOM-IoT: A Benchmark Dataset for Cross-Protocol Attack Evolution and Adversarial Learning in IoT and IIoT Cybersecurity},
  author       = {Wakili, Abubakar  et  al.  },
  year         = {2025},
  url          = {https://github.com/<your-repo-link>},
}

