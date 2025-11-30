# ⚛️ Quantum Chemistry on NISQ Devices: From Standard VQE to ADAPT-VQE

![Project Banner](assets/C4H4_NOISE_Dashboard.png)
> *The ultimate stress test: C4H4 Potential Energy Surface under simulated quantum noise.*

## 📖 Project Vision

This project explores the limits of **Noisy Intermediate-Scale Quantum (NISQ)** devices for chemical simulation. By benchmarking **Standard UCCSD-VQE** against the adaptive **ADAPT-VQE** algorithm, we demonstrate how shallow, adaptive circuits can survive noise environments where standard methods fail.

The study focuses on two systems:
1.  **^+$ (Trihydrogen Cation):** A benchmark system for validating Jahn-Teller distortion.
2.  **$ (Cyclobutadiene):** A strongly correlated system requiring Active Space simulations to capture its rectangular-to-square isomerization.

---

## 🎮 Interactive Dashboard Features

This is not just a collection of scripts—it is a fully interactive **Quantum Chemistry Application**. The notebooks feature a custom-built GUI powered by `ipywidgets`.

### ✨ Key Capabilities (As seen in `C4H4VQEDashboard` class):

* **🎚️ Dynamic Geometry Control:**
    * Drag sliders to morph the molecule from Rectangular ({2h}$) to Square ({4h}$) in real-time.
    * Visual feedback on Potential Energy Surface (PES) navigation.

* **🕹️ Simulation Modes:**
    * **Singlet vs. Triplet:** Toggle between spin states to analyze the ground state crossover.
    * **Mock vs. Real Calculation:** Instantly switch between pre-computed data (for demos) and real-time quantum simulation.

* **🚀 Batch Execution & Logging:**
    * **One-Click Batch Run:** Execute full noise model sweeps across multiple geometries with a single button click.
    * **Live Execution Log:** A centralized logging window tracks gradient convergence and optimizer steps in real-time, just like a production software.

> *👉 Experience it now: Navigate to `notebooks/ADAPT-VQE/ADAPT-VQE-C4H4.ipynb` and click "Run All".*

---

## 📊 Dashboard Gallery

### 1. The Challenge: Noise Resilience (C4H4 & H3+)
Comparing how algorithms handle Depolarizing and Readout noise.

| **C4H4 (Cyclobutadiene)** | **H3+ (Trihydrogen Cation)** |
|:---:|:---:|
| ![C4H4 Noise](assets/C4H4_NOISE_Dashboard.png) | ![H3+ Noise](assets/H3+_NOISE_Dashboard.png) |
| *ADAPT-VQE maintains structure despite noise* | *Validating noise thresholds for chemical accuracy* |

### 2. The Solution: ADAPT-VQE (Adaptive Ansatz)
Demonstrating circuit compactness and convergence.

| **C4H4 ADAPT-VQE** | **H3+ ADAPT-VQE** |
|:---:|:---:|
| ![C4H4 ADAPT](assets/C4H4_ADAPT-VQE_Dashboard.png) | ![H3+ ADAPT](assets/H3+_ADAPT-VQE_Dashboard.png) |
| *Selective operator growth for strong correlation* | *Rapid convergence with minimal parameters* |

### 3. The Baseline: Standard UCCSD-VQE
Establishing the ground truth against FCI (Full Configuration Interaction).

| **C4H4 Standard** | **H3+ Standard** |
|:---:|:---:|
| ![C4H4 Standard](assets/C4H4_STANDARD_Dashboard.png) | ![H3+ Standard](assets/H3+_STANDARD_Dashboard.png) |
| *Deep circuits susceptible to noise accumulation* | *Perfect FCI recovery in ideal conditions* |

---

## 📂 Project Structure

```text
├── assets/                 # Project Dashboards & Visualization
├── figures/                # Exported high-res plots
├── notebooks/
│   ├── STANDARD-VQE/       # Phase 1: Benchmark (UCCSD)
│   │   ├── 01_H3+_JahnTeller.ipynb
│   │   └── 02_C4H4_Jahn_Teller_VQE_EN.ipynb
│   ├── ADAPT-VQE/          # Phase 2: Algorithm Implementation
│   │   ├── ADAPT-VQE-C4H4.ipynb  <-- 🌟 MAIN INTERACTIVE DEMO
│   │   └── H3+.ipynb
│   └── NOISE/              # Phase 3: Noise Simulation (The Core Highlight)
│       ├── C4H4.ipynb      # Includes custom noise models & error analysis
│       ├── H3+.ipynb
│       └── ... (Pickled results)
├── results/                # Generated data (JSON/CSV)
├── src/                    # Helper functions (Molecule definitions)
└── tests/                  # Environment & Unit tests
```

## 🗝️ Key Findings

1.  **Circuit Depth Reduction:** ADAPT-VQE reduced parameter count by over **90%** compared to Standard UCCSD for $, while maintaining chemical accuracy.
2.  **Noise Robustness:** In the noise simulation (Phase 3), ADAPT-VQE showed a **67% pass rate** for chemical accuracy at 0.05% noise, whereas deep UCCSD circuits degraded significantly.
3.  **Singlet State Priority:** For the $ showcase, we focused noise simulations on the **Singlet Ground State**, demonstrating the algorithm's capability to resolve the rectangular stable isomer.

## 🛠️ Tech Stack

* **Quantum Framework:** Qiskit (Nature, Aer, Primitives)
* **Chemistry Driver:** PySCF
* **Analysis:** NumPy, Matplotlib, Pandas
* **Interactive UI:** **ipywidgets** (Sliders, Buttons, Output widgets)
* **Simulation:** Custom Active Space Transformer (4e, 4o) & Generalized Operator Pool

## 🚀 Getting Started

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/YourUsername/Quantum-Chemistry-ADAPT-VQE.git
    ```
2.  **Install dependencies:**
    ```bash
    pip install qiskit qiskit-nature qiskit-aer pyscf matplotlib ipywidgets
    ```
3.  **Run the Interactive Showcase:**
    Navigate to `notebooks/ADAPT-VQE/ADAPT-VQE-C4H4.ipynb` and launch the dashboard.

## 🔮 Future Roadmap

* [ ] **Phase 4:** Excited States calculation using **Variational Quantum Deflation (VQD)** to determine HOMO-LUMO gaps.
* [ ] Real Hardware Execution: Porting simplified ADAPT circuits to IBM Quantum hardware.

---
*Created by [Your Name] | 2024*
