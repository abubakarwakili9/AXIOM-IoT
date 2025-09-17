# AXIOM-IoT  
*A Benchmark Dataset for Intrusion Detection, Cross-Protocol Attack Evolution, and Adversarial Learning in IoT and IIoT Cybersecurity*

---

## 📖 Overview
AXIOM-IoT is a benchmark dataset designed to advance **intrusion detection research** in Internet of Things (IoT) and Industrial IoT (IIoT) environments.  
It addresses three critical challenges:

1. **Cross-Protocol Coverage** – attacks span **MQTT, CoAP, HTTP, DNS, TLS/SSL, SCADA/Modbus, Wi-Fi, and ARP**.  
2. **Attack Evolution** – progressive stages of cyber kill chains are represented.  
3. **Adversarial Learning** – adversarial samples are included for robustness testing in ML-based IDS.

---

## 📂 Repository Structure
AXIOM-IoT/
├─ data/ # Full + model-ready CSVs
├─ pcaps/ # 12 representative micro-PCAPs
├─ rules/ # IDS rules (Zeek, Suricata, Snort)
│ └─ axiom-zeek/ # Example Zeek policy scripts
├─ notebooks/ # Jupyter notebooks (generation + validation)
├─ src/ # Dataset generation source code
├─ docs/ # Dataset card, schema, Zeek mapping
├─ MANIFEST.sha256 # Integrity verification
├─ LICENSE # License (Apache 2.0 / MIT suggested)
└─ README.md # This file


---

## 📊 Dataset Characteristics
- **Samples:** 52,500
- **Features:** 90 (model-ready) / 109 (full)
- **Classes:** Binary (0 = benign, 1 = attack)
- **Protocols Covered:** MQTT, CoAP, HTTP, DNS, TLS/SSL, SCADA/Modbus, Wi-Fi, ARP
- **File Formats:**
  - `*_full.csv` → complete dataset
  - `*_modelready.csv` → preprocessed for ML
  - `*.pcap` → protocol-level traffic captures

---

## 🔧 Generation Pipeline
1. **Synthetic traffic simulation** (benign + attack samples).  
2. **Feature extraction** → core flows, DNS, TLS, MQTT, SCADA, Wi-Fi, ARP.  
3. **Adversarial augmentation** → gradient anomalies, confidence degradation, poisoning.  
4. **Post-processing** → protocol smearing, type coercion, adversarial flag scrub.  
5. **Validation** → baseline ML benchmarks and Zeek compatibility tests.

---

## 🛠 Post-Processing
- **Manifest Hashing:** integrity ensured via `MANIFEST.sha256`.  
  ```bash
  sha256sum -c MANIFEST.sha256
  
  
Schema Documentation: see docs/schema.md
Zeek Mapping: features aligned with Zeek log formats.

Baseline Results

Random Forest baseline (10-fold CV, hold-out split):

Accuracy: ~0.89

Macro-F1: ~0.79

Adversarial robustness: ~0.94

💡 Moderate difficulty — leaves room for novel ML, DL, and adversarial defense methods.

Future Opportunities 

AXIOM-IoT was designed to emphasize cross-protocol diversity, attack evolution, and adversarial robustness in IoT and IIoT security research. While comprehensive, the dataset also opens several promising directions for future work:

Protocol Specialization: Certain protocol families (e.g., ICMP, ARP, Wi-Fi) are intentionally lightweight in this release to keep focus on cross-protocol benchmarks. Future extensions can enrich these areas for deeper protocol-specific studies.

Multi-Class Labelling: The dataset currently provides binary labels (benign vs. attack) for accessibility. Researchers can easily extend this into multi-class tasks (e.g., per-attack type) for fine-grained IDS evaluation.

Dynamic Environments: This release prioritizes structured traffic and adversarial variants. Future community contributions may explore live IoT deployments or federated edge scenarios to complement the benchmark.





IDS Rules

Sample IDS rules derived from dataset features are included in rules/axiom-zeek/



@dataset{axiom_iot_2025,
  title        = {AXIOM-IoT: A Benchmark Dataset for Intrusion Detection, Cross-Protocol Attack Evolution, and Adversarial Learning in IoT and IIoT Cybersecurity},
  author       = {Wakili, Abubakar et al.},
  year         = {2025},
  url          = {https://github.com/<your-repo-link>}
}


Contact

Maintainer: Abubakar Wakili
PhD Researcher, Euromed University of Fez, Morocco
a.wakili@ueuromed.org

License

This project is licensed under the MIT License - see the LICENSE file for details.