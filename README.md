<<<<<<< HEAD
# 🔐 Blockchain-Based Log Integrity Analysis  
### *(Comparative Study using Cryptographic Hashing & Blockchain)*

<p align="center">
  <img src="https://img.shields.io/badge/Focus-Blockchain%20Analysis-blue?style=for-the-badge" />
  <img src="https://img.shields.io/badge/Hashing-SHA--256-green?style=for-the-badge" />
  <img src="https://img.shields.io/badge/Platforms-Ganache-purple?style=for-the-badge" />
</p>

---

## 🚀 Overview

This project is **not a full blockchain logging system**, but a **comparative study** that explores how blockchain can be used to verify log integrity.

The focus is on analyzing:

- ⚡ **Latency**
- 💰 **Transaction Cost**
- 📊 **Throughput**
- ⏱️ **Verification Time**



---

## 🧠 Core Idea

Instead of storing logs directly, we:
Log Data → SHA-256 Hash → Store Hash on Blockchain

Later:
Recalculate Hash → Compare with Blockchain → Detect Changes


✔️ If hashes match → Data is authentic  
❌ If hashes differ → Data has been modified  

---

## 🎯 Objective

The goal of this project is to:

- Evaluate blockchain performance for log verification    
- Measure cost, speed, and efficiency  
- Understand feasibility of blockchain-based integrity systems  

---

## 📊 What This Study Analyzes

| Metric            | Description |
|------------------|------------|
| ⚡ Latency        | Time taken to confirm transaction |
| 💰 Cost           | Transaction fee per log |
| 📊 Throughput     | Number of transactions per second |
| ⏱️ Verification   | Time to validate log integrity |

---

## 🖼️ Conceptual Understanding

<p align="center">
  <img src="./images/conceptual-diagram.png" width="80%" />
</p>

> Hashing ensures that even a small change in data produces a completely different output, making tampering detectable.

---

## ⚙️ Tech Used

- **Node.js** → Processing  
- **SHA-256** → Hash generation  
- **Ganache** → Local Blockchain platforms  
- **Python** → Writing Code  

---

## 🛠️ Setup & Usage

---

### 1. Clone the Repository

```bash
git clone https://github.com/RajveerSinghBisht/blockchain-logs-calculator.git
cd blockchain-log-calculator
```
### 2. Install Dependencies

```bash
npm install
```
### 3. Create Required File (IMPORTANT)
```bash
You must create a file named:
results.csv

👉 Place it in the root directory of the project.

This file will store:
-transaction time
-cost
-verification results
```
### 4. Run the Project
```bash
python experiment.py
```
=======
# 🔐 Blockchain-Based Log Integrity Analysis

### Workload-Driven Comparative Evaluation of Traditional and Blockchain-Based Logging

---

## 📌 About

This repository contains the implementation and experimental artifacts for a comparative study of **traditional file-based logging** and **blockchain-based logging** for tamper-evident log integrity.

The study does not propose a new blockchain logging architecture. Instead, it evaluates the practical performance and integrity trade-offs of the two approaches under controlled workloads.

### Evaluated workloads

| Workload | Log Entries |
|:---:|---:|
| 🟢 Small | 100 |
| 🟡 Medium | 1,000 |
| 🟠 Large | 10,000 |
| 🔴 High-volume | 50,000 |

The evaluation examines:

- ⚡ Write latency
- 📈 Throughput
- ⏱️ Verification time
- ⛽ Gas consumption
- 💰 Estimated Ethereum transaction cost
- 🔬 Blockchain write-latency components
- 🛡️ Tampering detection

---

## 🧩 How It Works

### Traditional Logging

```text
Log Entry
    │
    ▼
Local File
```

### Blockchain-Based Logging

```text
Log Entry
    │
    ▼
Local Log File
    │
    ▼
SHA-256 Hash
    │
    ▼
Blockchain Transaction
    │
    ▼
On-Chain Hash
```

During verification:

```text
Local Log Entry
      │
      ▼
Recompute SHA-256
      │
      ▼
Retrieve On-Chain Hash
      │
      ▼
Compare Hashes
      │
 ┌────┴─────┐
 ▼          ▼
MATCH    MISMATCH
 │          │
 ▼          ▼
Valid    Integrity
         Violation
```

---

## 📊 Experimental Metrics

| Metric | Description |
|---|---|
| **Write Latency** | Time required to process and store a log entry |
| **Throughput** | Number of log entries processed per second |
| **Verification Time** | Time required to recompute and compare a log-entry hash |
| **Gas Consumption** | Gas consumed by blockchain transactions |
| **Estimated Ethereum Transaction Cost** | Theoretical Ethereum transaction cost calculated from measured gas consumption |
| **Component Timing** | Breakdown of blockchain write latency into measurable stages |

---

## 🛡️ Tampering Evaluation

The blockchain-based implementation is evaluated against:

| Attack Scenario | Description |
|---|---|
| Single-entry modification | Modification of one stored record |
| Multiple-entry modification | Modification of multiple records |
| Deletion | Removal of an existing record |
| Insertion | Insertion of an additional record |
| Reordering | Change in record ordering |
| Truncation | Removal of trailing log records |

Verification compares the SHA-256 digest of the local record with the corresponding hash stored on the blockchain.

---

## ⛓️ Blockchain Configuration

All blockchain experiments use **Ganache**, a local Ethereum development blockchain.

The local blockchain provides:

- Controlled execution conditions
- Ethereum-compatible transactions
- Smart-contract execution
- Gas-consumption measurements
- No real Ethereum transaction fees

### Smart Contract

```solidity
// SPDX-License-Identifier: MIT
pragma solidity ^0.8.0;

contract LogStorage {
    string[] public hashes;

    function storeHash(string memory hash) public {
        hashes.push(hash);
    }

    function getHash(uint index) public view returns (string memory) {
        return hashes[index];
    }

    function getCount() public view returns (uint) {
        return hashes.length;
    }
}
```

---

## 💰 Cost Estimation

No real Ethereum transaction fees were paid during the experiments.

All blockchain experiments were performed on a local Ganache blockchain. Reported Ethereum costs are therefore **theoretical estimates** derived from measured gas consumption using:

```text
Gas Price    = 20 Gwei
ETH/USD Rate = $1,987.68
```

The reported estimate covers the transaction cost associated with storing log-entry hashes. The one-time smart-contract deployment cost is excluded from the workload-based comparison.

Actual public Ethereum costs would vary with network congestion, gas prices, and ETH/USD exchange rates.

---

## 📁 Repository Contents

```text
blockchain-logs-calculator/
│
├── README.md
├── requirements.txt
│
├── blockchain_logger.py
├── blockchain_logger_profile.py
├── traditional_logger.py
├── deploy_contract.py
├── experiment.py
├── plot.py
│
├── contract_config.json
│
├── results.csv
├── component_times.csv
└── tampering_results.csv
```

### Python Scripts

| File | Purpose |
|---|---|
| `blockchain_logger.py` | Blockchain-backed logging and verification |
| `blockchain_logger_profile.py` | Component-level blockchain latency profiling |
| `traditional_logger.py` | Traditional file-based logging baseline |
| `deploy_contract.py` | Solidity compilation and contract deployment |
| `experiment.py` | Workload-based experimental execution |
| `plot.py` | Experimental result visualization |

### Experimental Data

| File | Description |
|---|---|
| `results.csv` | Main workload-based experimental results |
| `component_times.csv` | Blockchain write-latency profiling results |
| `tampering_results.csv` | Tampering evaluation results |
| `contract_config.json` | Deployed contract address and ABI |

The CSV files are included as experimental artifacts for result inspection and reproducibility.

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/RajveerSinghBisht/blockchain-logs-calculator.git
cd blockchain-logs-calculator
```

### 2. Create a Python environment

```bash
python -m venv venv
```

Windows:

```bash
venv\Scripts\activate
```

Linux/macOS:

```bash
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

## 🚀 Running the Experiments

### 1. Start Ganache

Start a local Ganache blockchain using the configuration required by the implementation.

The current deployment script connects to:

```text
http://127.0.0.1:7545
```

### 2. Deploy the smart contract

```bash
python deploy_contract.py
```

The deployment script compiles the Solidity contract using Solidity `0.8.0`, deploys it to Ganache, waits for the transaction receipt, and saves the deployed contract address and ABI to:

```text
contract_config.json
```

### 3. Run the workload experiment

```bash
python experiment.py
```

The experiment measures the traditional and blockchain-based logging implementations and records the results in:

```text
results.csv
```

### 4. Generate plots

```bash
python plot.py
```

---

## 🔬 Reproducibility

The repository provides the implementation and experimental artifacts used in the study, including:

- Python implementation
- Solidity smart-contract implementation
- Contract deployment script
- Workload experiment script
- Latency profiling implementation
- Plotting implementation
- Experimental result files
- Tampering evaluation results
- Contract configuration

The evaluated blockchain design uses **one blockchain transaction per log entry**. Therefore, the reported throughput and transaction-cost characteristics apply specifically to this implementation.

Architectural alternatives such as batching, periodic commitments, and Merkle-tree-based anchoring may reduce transaction overhead and improve scalability, but are outside the primary experimental comparison.

---

## ⚠️ Interpretation

The study evaluates a performance-versus-integrity trade-off between traditional file-based logging and blockchain-based logging.

The blockchain-based implementation introduces additional hashing and blockchain transaction overhead while providing an independently stored integrity reference that can be used to detect unauthorized modifications.

The results should not be interpreted as evidence that blockchain-based logging universally replaces conventional logging.


>>>>>>> 865aca9 (Update research implementation and experimental results)
