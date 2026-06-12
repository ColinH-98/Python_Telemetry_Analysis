# Python Learning Portfolio

A comprehensive Python learning project covering logic fundamentals, control flow, and real-world data analytics applications in motorsport telemetry analysis.

## Project Overview

This portfolio demonstrates Python skill development through two main learning modules:

- **Practice Logic** - Control flow and iteration patterns
- **Pitstop Telemetry Analysis** - Pandas, NumPy, and Matplotlib for data analysis and visualization

## Features

### Data Generation & Analysis
- **Telemetry Data Generation** - Simulates F1 race telemetry data with lap times and tire wear
- **Predictive Analytics** - Lap time prediction based on tire degradation
- **Pit Stop Analysis** - Analysis of pit stop impacts on performance
- **Visualization** - Comprehensive charts and plots for data insights

### Key Capabilities
- CSV data handling and manipulation
- Statistical analysis (mean, min, filtering)
- Multi-axis plotting with Matplotlib
- Data prediction and trend analysis
- Tire degradation modeling

## Project Structure

```
python_learning/
├── Practice_logic/
│   └── logic_loops.py         # Control flow and iteration examples
├── Pitstop_telemetry_analysis/
│   ├── generate_telemetry.py  # Generate telemetry datasets
│   ├── generate_telem_pred.py # Generate prediction datasets
│   ├── generate_tele_pitstop.py # Generate pit stop datasets
│   ├── data_analytics.py      # Core data analysis
│   ├── tele_data_analysis.py  # Telemetry-specific analysis
│   ├── tele_data_pred_analysis.py # Prediction analysis
│   ├── tele_data_pitstop_analysis.py # Pit stop analysis
│   ├── tyre_deg.py            # Tire degradation analysis
│   └── *.csv                  # Generated datasets
├── requirements.txt           # Python dependencies
└── README.md                  # This file
```

## Installation

### Prerequisites
- Python 3.7 or higher
- pip (Python package manager)

### Setup

1. Clone the repository:
```bash
git clone https://github.com/yourusername/python-learning.git
cd python-learning
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

### Practice Logic Exercises
```bash
cd Practice_logic
python logic_loops.py
```

### Telemetry Analysis

#### Generate Datasets
```bash
cd Pitstop_telemetry_analysis
python generate_telemetry.py      # Generates telemetry_lap_data.csv
python generate_telem_pred.py     # Generates prediction datasets
python generate_tele_pitstop.py   # Generates pit stop datasets
```

#### Run Analyses
```bash
cd Pitstop_telemetry_analysis

# Core data analysis
python data_analytics.py

# Telemetry-specific analysis
python tele_data_analysis.py

# Prediction analysis
python tele_data_pred_analysis.py

# Pit stop analysis
python tele_data_pitstop_analysis.py

# Tire degradation analysis
python tyre_deg.py
```

## Learning Outcomes

This portfolio demonstrates proficiency in:
- ✅ Control flow and iteration patterns (loops, conditionals)
- ✅ Data structures (lists, dictionaries, DataFrames)
- ✅ Data manipulation with Pandas
- ✅ Numerical computing with NumPy
- ✅ Data visualization with Matplotlib
- ✅ Statistical analysis and modeling
- ✅ Working with CSV files and data I/O
- ✅ Real-world data analysis workflows
- ✅ Performance analysis and trend identification

## Key Analyses

### Lap Time Analysis
- Identifies fastest laps
- Calculates average performance metrics
- Visualizes lap time trends
- Correlates tire wear with performance degradation

### Predictive Modeling
- Predicts lap times based on tire condition
- Models performance degradation
- Analyzes prediction accuracy

### Pit Stop Impact
- Analyzes effect of pit stops on race performance
- Compares strategies and timing

## Dataset Format

All datasets follow a consistent CSV format with the following columns:
- `lap` - Lap number (integer)
- `time` - Lap time in seconds (float)
- `tyre_wear` - Tire wear factor 0-1 (float)
- Additional fields for specific analyses (speed, fuel, etc.)

## Technologies Used

- **Python 3.7+**
- **Pandas** - Data manipulation and analysis
- **NumPy** - Numerical computing
- **Matplotlib** - Data visualization

## Future Enhancements

- [ ] Interactive dashboards with Plotly
- [ ] Advanced statistical modeling
- [ ] Machine learning predictions
- [ ] Web-based visualization interface
- [ ] Real F1 data integration

## License

This project is open source and available under the MIT License.

## Author

Created as a portfolio project for demonstrating Python data analysis skills.

---

**Note**: This is an educational project. All data is synthetically generated for learning purposes.
