# Blockchain Wallet Trust Score Analyzer

## Overview

The Blockchain Wallet Trust Score Analyzer is a blockchain analytics application designed to evaluate the trustworthiness of Ethereum wallet addresses using publicly available blockchain transaction data. The system retrieves transaction information through the Etherscan API and applies a multi-factor scoring framework to assess wallet activity, interaction diversity, and overall behavioral patterns.

The project was developed to explore blockchain analytics techniques and demonstrate how transaction-level data can be transformed into meaningful insights. Instead of focusing solely on transaction volume, the application combines multiple indicators to generate a trust score and provide a structured assessment of wallet behavior.

---

## Problem Statement

Blockchain networks provide complete transaction transparency, yet interpreting wallet activity remains challenging for users, researchers, and developers. A wallet may have thousands of transactions, but transaction count alone does not provide sufficient information about reliability, activity level, or network participation.

This project addresses the problem by creating a framework that analyzes wallet transaction history and interaction patterns to generate a trust score. The objective is to provide a simplified yet informative representation of wallet behavior using blockchain data.

---

## Objectives

- Retrieve real-time Ethereum wallet transaction data.
- Analyze wallet activity using blockchain transaction records.
- Measure interaction diversity through unique wallet connections.
- Generate a trust score based on predefined evaluation metrics.
- Present results through an interactive dashboard.
- Demonstrate practical blockchain analytics using publicly accessible data.

---

## Features

### Wallet Analysis

- Accepts any valid Ethereum wallet address.
- Retrieves transaction history through the Etherscan API.
- Processes blockchain data in real time.

### Trust Score Generation

The trust score is calculated using multiple evaluation factors:

- Transaction Activity Score
- Network Diversity Score
- Wallet Maturity Score

The final trust score ranges from 0 to 100.

### Wallet Statistics

The dashboard provides:

- Total Transaction Count
- Number of Unique Address Interactions
- Trust Score
- Wallet Status Classification

### Risk Assessment

The system identifies wallet behavior patterns and classifies wallets into categories such as:

- Highly Trusted
- Moderate Trust
- Low Trust

### Interactive Dashboard

A Streamlit-based interface allows users to:

- Enter wallet addresses
- Execute blockchain analysis
- View trust scores
- Review wallet statistics
- Examine trust score breakdowns

---

## System Architecture

### Data Collection Layer

- Ethereum Blockchain
- Etherscan API V2

### Processing Layer

- Transaction Extraction
- Data Cleaning
- Metric Calculation
- Trust Score Computation

### Presentation Layer

- Streamlit Dashboard
- Wallet Statistics
- Score Visualization
- Risk Assessment Output

---

## Trust Score Methodology

The trust score is derived from three core metrics:

### 1. Activity Score

Measures overall wallet activity based on transaction volume.

Factors considered:

- Total number of transactions
- Historical activity level

### 2. Network Diversity Score

Evaluates how broadly a wallet interacts with other addresses.

Factors considered:

- Number of unique wallet interactions
- Breadth of network participation

### 3. Maturity Score

Represents the wallet's established presence based on transaction history.

Factors considered:

- Long-term activity indicators
- Transaction history depth

### Final Score

Final Trust Score = Activity Score + Network Diversity Score + Maturity Score

Maximum Score: 100

---

## Technologies Used

### Programming Language

- Python

### Framework

- Streamlit

### APIs

- Etherscan API V2

### Libraries

- Requests
- Streamlit

### Data Sources

- Ethereum Blockchain
- Etherscan Explorer Services

---

## Installation

### Clone Repository

```bash
git clone https://github.com/your-username/blockchain-wallet-trust-score-analyzer.git
```

### Navigate to Project Directory

```bash
cd blockchain-wallet-trust-score-analyzer
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Configure API Key

Open `score.py` and replace:

```python
API_KEY = "YOUR_ETHERSCAN_API_KEY"
```

with your Etherscan API key.

### Run Application

```bash
streamlit run app.py
```

---

## Usage

1. Launch the application.
2. Enter an Ethereum wallet address.
3. Click the Analyze button.
4. Review:
   - Trust Score
   - Wallet Status
   - Transaction Statistics
   - Risk Assessment
   - Score Breakdown

---

## Example Analysis Output

### Wallet Information

- Trust Score: 100/100
- Wallet Status: Highly Trusted
- Transactions: 10,000
- Unique Address Interactions: 2,170

### Score Breakdown

- Activity Score: 40
- Network Diversity Score: 30
- Maturity Score: 30

---

## Applications

Potential applications of this project include:

- Blockchain analytics research
- Wallet behavior assessment
- Educational blockchain demonstrations
- Trust evaluation frameworks
- Decentralized ecosystem analysis
- Blockchain data visualization

---

## Limitations

The current version is intended as an educational and analytical prototype.

Limitations include:

- Analysis is limited to Ethereum wallet data.
- Trust scores are based on predefined heuristics.
- No machine learning models are currently used.
- Wallet age and advanced behavioral analysis are not yet incorporated.
- Smart contract interaction analysis is not included.

---

## Future Improvements

Planned enhancements include:

- Wallet age analysis
- Transaction trend visualization
- Behavioral anomaly detection
- Machine learning-based trust prediction
- Smart contract interaction analysis
- Multi-chain support
- Risk scoring framework
- Historical activity timeline charts
- Advanced blockchain intelligence metrics

---

## Conclusion

The Blockchain Wallet Trust Score Analyzer demonstrates how publicly available blockchain data can be transformed into meaningful analytical insights. By combining transaction activity, interaction diversity, and maturity indicators, the system provides a structured approach for evaluating Ethereum wallet behavior through an accessible and interactive dashboard.

This project serves as a practical introduction to blockchain analytics while establishing a foundation for more advanced trust evaluation and behavioral analysis systems.