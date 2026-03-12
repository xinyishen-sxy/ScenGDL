# ScenGDL
This repository contains the code, dataset, and supplementary materials for ScenGDL. The code implements ScenGDL, a smart-contract vulnerability detection and localization framework based on temporal scenarios and graph convolution networks (GCN).

## Directory Structure
```plaintext
ScenGDL
├── requirements.txt  # Dependencies list
├── data  # Raw smart contract data directory (contract address)
│   ├── timestamp  # timestamp raw data
│   ├── overflow  # Integer overflow raw data
│   └── reentrancy  # Reentrancy raw data
├── dataset  # Processed graph data directory
│   ├── overflow/processed  # Processed overflow graph data
│   └── reentrancy/processed  # Processed reentrancy graph data
├── CTSG  # Contract Temporal Scenario Graph generation module
│   ├── utils  # Execution scripts (feature extraction, graph building)
│   ├── aggregated_node.py  # Scenario representation class
│   ├── bigram_type.py  # Opcode abstraction and bigram feature class
│   ├── myError.py  # Error handling class
│   └── node.py  # Node modeling class
└── gcn_model  # Graph Convolutional Network model directory
    ├── __init__.py
    ├── build_dataset.py  # Data loader for graph structures
    ├── gcn.py  # GCN architecture definition
    ├── graph_data.py  # Graph data processing
    ├── model.pth  # Trained model weights
    ├── test.py  # Model evaluation script
    └── train.py  # Model training script
```

## Installation

### Prerequisites

- Python 3.8+ (recommended)
- pip (Python package manager)

### Install Dependencies

1. Clone this repository and navigate to the project root directory:

   ```
   cd ScenGDL
   ```

2. (Optional but recommended) Create and activate a virtual environment:

   ```
   python -m venv venv
   # For Windows
   venv\Scripts\activate
   # For Linux/macOS
   source venv/bin/activate
   ```

3. Install required dependencies:

   ```
   pip install -r requirements.txt
   ```

## Dataset

All experimental data is stored in the `data` and `dataset` directories, including raw vulnerable smart contracts and the processed graph data ready for the GCN model. The primary vulnerability types evaluated are Integer Overflow and Reentrancy.

## Run Experiments

To reproduce the vulnerability detection and localization results reported in the paper, please execute the following steps sequentially.

### 1. Data Preprocessing & CTSG Generation

First, navigate to the CTSG utilities directory to extract temporal scenarios, build graphs, and perform opcode abstraction:

```
cd CTSG/utils/
python extract_scenarios.py
python build_graph.py
python build_features.py
```

*(The generated scenario graphs and features will be automatically saved to the `dataset` directory).*

### 2. Model Training

Once the datasets are built, navigate to the model directory to train the Graph Convolutional Network:

```
cd ../../gcn_model/
python train.py
```

*(The trained model weights will be saved as `model.pth`).*

### 3. Model Evaluation

To evaluate the scenario-level vulnerability localization performance (e.g., Recall, F1-score) using the trained model, run:

```
python test.py
```