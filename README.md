# Thermodynamic Cycle Calculator — Ideal Gas & Aircraft Engine Cycles

**Aerospace / Thermal Engineering Analysis Tool**  
*Developed by Harsh Khambekar — B.S. in Design and Maintenance of Aircraft Engines, Samara National Research University, Russia*

---

## Overview

This project is a first-principles thermodynamic cycle solver for ideal gases, built around the universal **polytropic process formulation**:

> **p · vⁿ = const**

Every leg of an aircraft engine or thermal power cycle is a special case of this single equation:

- **Isobaric** combustion / heat addition: `n = 0`
- **Isochoric** heat addition / rejection: `n = ∞`
- **Isothermal** compression / expansion: `n = 1`
- **Isentropic (adiabatic)** compression / expansion: `n = k = c_p / c_v`
- **General polytropic** processes: arbitrary `n`

The calculator supports **4-process and 5-process closed cycles**, automatically solves missing state parameters `(P, V, T)`, evaluates state and path thermodynamic properties, verifies First/Second Law cycle closure, and plots **P–V** and **T–s** diagrams.

---

## Engineering Scope & Coverage

Approximately **95% of standard engineering ideal-gas cycles** fall within 4-point or 5-point polytropic cycles. This tool covers:

| Cycle | Application | Process Structure |
| :--- | :--- | :--- |
| **Brayton / Joule** | Turbojet / Turbofan / Gas Turbine core | 2 Adiabatic, 2 Isobaric |
| **Dual / Sabathe** | Modern Aircraft Piston Engines | 2 Adiabatic, 1 Isochoric, 1 Isobaric, 1 Isochoric |
| **Otto** | Spark-Ignition Engines | 2 Adiabatic, 2 Isochoric |
| **Diesel** | Compression-Ignition Engines | 2 Adiabatic, 1 Isobaric, 1 Isochoric |
| **Carnot** | Theoretical Maximum Efficiency Benchmark | 2 Isothermal, 2 Adiabatic |
| **Stirling / Ericsson** | External Combustion / Regenerative Engines | 2 Isothermal + Isochoric / Isobaric |
| **Atkinson** | Over-Expanded Piston Cycles | 2 Adiabatic, 1 Isochoric, 1 Isobaric |

---

## Key Features

- **Universal Polytropic Framework:** One governing equation handles all five process types without approximations.
- **Automated State Reconstruction:** Enter known values at cycle points (`0` for unknown); the solver reconstructs missing `P`, `V`, `T` using ideal gas relations and process equations.
- **Complete Thermodynamic Tables:**
  - **State parameters:** `P`, `V`, `T`, `u = c_v·T`, `i = c_p·T`, `s`
  - **Process quantities:** `n`, `c`, `ΔU`, `Δi`, `ΔS`, `q`, `l`
  - **Cycle performance:** `q1`, `q2`, `q_net`, `l_net`, `η_t`
- **Cycle Closure Verification:**
  - `ΔU_cycle = Δi_cycle = ΔS_cycle = 0`
  - `l_net = q_net = q1 - q2`
- **Built-in P–V and T–s Plotting:** Uses Python’s standard `tkinter` library (no external plotting dependencies required).
- **GOST / European Thermodynamic Notation:** Uses `i` for specific enthalpy and `l` for specific work, with a built-in glossary for clarity (`i ≡ h`, `l ≡ w`).

---

## Units & Sign Conventions

- Pressure: **Pa**
- Specific volume: **m³/kg**
- Temperature: **K**
- Specific energy / work / heat: **J/kg**
- Specific entropy: **J/(kg·K)**
- Heat supplied (`q > 0`) and work output (`l > 0`) follow standard engineering sign conventions.

---

## How to Run

Requires **Python 3** (standard library only: `math` and `tkinter`).

```bash
git clone https://github.com/harshkhamberkar/Thermodynamic-Cycle-Calculator-Plotter.git
cd Thermodynamic-Cycle-Calculator-Plotter
python "Thermodynamic Cycle Calculator Python Script.py"
