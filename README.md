# CI/CD ML Model Pipeline

An automated machine learning pipeline integrating data versioning, model training, automated testing, and web API deployment using GitHub Actions, DVC, Pytest, FastAPI, and Docker.

## Project Structure

```
.
├── .github/workflows/    # CI/CD workflow configurations
│   ├── test_training.yaml # Runs tests and trains model on push/PR
│   └── deploy_app.yaml    # Builds Docker image and tests application on main push
├── application/         # FastAPI web application and tests
│   ├── main.py          # FastAPI application entry point
│   └── tests/           # Web app test suite
├── training/            # Model training scripts and tests
│   ├── train.py         # Linear regression model training script
│   └── tests/           # Training pipeline test suite
├── data/                # Data storage directory (tracked via DVC)
├── models/              # Serialized model artifacts (.pkl)
├── dvc.yaml             # DVC pipeline definition
├── params.yaml          # Hyperparameter and training parameters
├── pytest.ini           # Pytest configuration
└── requirements.txt     # Python dependencies
```

## Workflow Architecture

1. **Continuous Integration (CI)**
   - Triggers on `push` and `pull_request`.
   - Installs dependencies from `requirements.txt`.
   - Pulls data artifacts via DVC.
   - Runs model training unit tests (`training/tests`).
   - Executes `train.py` to train the model and save `models/model.pkl`.

2. **Continuous Deployment (CD)**
   - Triggers on `push` to the `main` branch.
   - Builds the Docker image (`my-ml-app`).
   - Executes application tests (`application/tests`).

## Setup and Installation

### Prerequisites
- Python 3.9+
- Git and DVC
- Docker (for containerized deployment)

### Local Environment Setup

1. Clone the repository and navigate to the project root:
   ```bash
   git clone <repository-url>
   cd CI-CD_ML_Model
   ```

2. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   # On Windows:
   venv\Scripts\activate
   # On Linux/macOS:
   source venv/bin/activate
   ```

3. Install required Python packages:
   ```bash
   pip install -r requirements.txt
   ```

4. Pull versioned data using DVC:
   ```bash
   dvc pull
   ```

## Usage

### Run Model Training
Run the training script manually or via DVC:
```bash
python training/train.py
```
Or execute the DVC pipeline stage:
```bash
dvc repro
```

### Run Tests
Execute training and application tests:
```bash
pytest training/tests
pytest application/tests
```

### Serve FastAPI Application
Start the API server using uvicorn:
```bash
uvicorn application.main:app --reload
```

### Build Docker Image
Build the container image locally:
```bash
docker build -t my-ml-app .
```
