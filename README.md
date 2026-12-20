# ESOLTY
### Intelligent Solar Energy Forecasting & Monitoring

ESOLTY is an AI-powered solar energy forecasting and monitoring platform designed to analyze photovoltaic production, forecast future solar power generation, and detect potential anomalies in solar energy systems.

## Project Objectives

- Collect solar energy and weather datasets.
- Process and validate time-series data.
- Forecast photovoltaic power production.
- Monitor solar energy production.
- Detect anomalies in solar power generation.
- Evaluate forecasting performance using statistical metrics.
- Provide an interactive monitoring dashboard.

## Project Status

Currently under active development.

### Current Development Phase

Data collection and validation.

## Architecture

```text
ESOLTY
├── Data Collection
├── Data Preprocessing
├── Power Forecasting
├── Anomaly Detection
├── Model Evaluation
└── Monitoring Dashboard
```

## Technology Stack

- Python
- Pandas
- NumPy
- Scikit-learn
- Matplotlib
- Jupyter Notebook
- Streamlit (planned)

## Project Structure

```text
dashboard/       Monitoring dashboard
data/            Solar and weather datasets
docs/            Technical documentation
models/          Machine learning artifacts
notebooks/       Data exploration
src/esolty/      Main application source code
tests/           Automated tests
```

## Installation

Clone the repository:

```bash
git clone https://github.com/YOUR-USERNAME/esolty.git
cd esolty
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Windows:

```bash
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Data Sources

The project will use solar energy and meteorological datasets from sources such as PVGIS and NREL.

Raw datasets are not included in the repository by default.

## Development Roadmap

- [x] Initial project structure
- [ ] PVGIS data collection
- [ ] Dataset validation
- [ ] Data preprocessing
- [ ] Solar power visualization
- [ ] Machine learning forecasting
- [ ] Forecast evaluation
- [ ] Anomaly detection
- [ ] Interactive dashboard
- [ ] Automated testing

## Disclaimer

Forecasting accuracy and system performance will be evaluated using documented datasets and appropriate validation procedures.

## Author

Developed as an independent AI and renewable energy engineering project.