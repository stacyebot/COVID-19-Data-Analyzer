# 📊 COVID-19 Data Visualization Tool

A comprehensive Python tool for analyzing and visualizing COVID-19 statistics across countries. Transform raw pandemic data into actionable insights with interactive charts and detailed reports.

![Python](https://img.shields.io/badge/python-3.6+-blue.svg)
![Pandas](https://img.shields.io/badge/pandas-latest-green.svg)
![Matplotlib](https://img.shields.io/badge/matplotlib-latest-orange.svg)

## ✨ Features

### 📈 Visualizations
- **Deaths vs Recovered Comparison** - Side-by-side bar chart analysis
- **Total Cases by Country** - Ranked visualization of most affected nations
- **Fatality Rate Analysis** - Comparative mortality rates across countries

### 📋 Analysis Tools
- **Top N Countries** - Analyze any number of most affected countries
- **Statistical Calculations** - Automated computation of key metrics
- **Summary Reports** - Comprehensive text-based analysis reports

### 🎯 Key Metrics Tracked
- Total confirmed cases
- Total deaths
- Total recovered
- Fatality rate (%)
- Average statistics per country

## 🚀 Quick Start

### Prerequisites
```bash
# Required Python packages
pip install pandas matplotlib numpy seaborn
```

### Installation
```bash
# Clone the repository
git clone https://github.com/YOUR-USERNAME/covid-analyzer.git
cd covid-analyzer

# Install dependencies
pip install -r requirements.txt
```

### Usage

#### Command Line Interface
```bash
python covid_analyzer.py
```

Follow the interactive menu to:
1. Visualize Deaths vs Recovered data
2. Compare Total Cases across countries
3. Analyze Fatality Rates
4. Generate detailed summary reports

#### Python Script Integration
```python
from covid_analyzer import CovidDataAnalyzer

# Initialize analyzer
analyzer = CovidDataAnalyzer('path/to/covid_data.csv')

# Get top 10 countries by cases
top_countries = analyzer.get_top_countries(n=10)

# Generate visualization
analyzer.plot_deaths_vs_recovered(n=10)

# Calculate statistics
stats = analyzer.calculate_statistics(top_countries)
print(f"Total Cases: {stats['total_cases']:,}")
print(f"Fatality Rate: {stats['fatality_rate']:.2f}%")

# Generate report
report = analyzer.generate_summary_report(n=10)
print(report)
```

## 📊 Example Output

### Deaths vs Recovered Visualization
```
Top 10 Countries
Deaths (Red) vs Recovered (Green) side-by-side comparison
Interactive Matplotlib chart with country labels
```

### Summary Report
```
============================================================
COVID-19 DATA ANALYSIS SUMMARY
============================================================

Top 10 Countries by Total Cases

------------------------------------------------------------
USA                  Cases:    50,000,000
India                Cases:    45,000,000
Brazil               Cases:    35,000,000
...

------------------------------------------------------------
OVERALL STATISTICS (Top Countries)
------------------------------------------------------------
Total Cases:                        175,000,000
Total Deaths:                         2,800,000
Total Recovered:                    153,000,000
Average Deaths/Country:                 280,000
Fatality Rate:                            1.60%
============================================================
```

## 🧪 Testing

Comprehensive test suite using PyTest ensures reliability and correctness.

### Running Tests
```bash
# Install pytest
pip install pytest pytest-cov

# Run all tests
pytest test_covid_analyzer.py -v

# Run with coverage report
pytest test_covid_analyzer.py --cov=covid_analyzer --cov-report=html
```

### Test Coverage
- ✅ Data loading and validation
- ✅ Statistical calculations
- ✅ Ranking and sorting algorithms
- ✅ Visualization generation
- ✅ Report formatting
- ✅ Error handling
- ✅ Edge cases

## 📁 Project Structure

```
covid-analyzer/
├── covid_analyzer.py           # Main application & CovidDataAnalyzer class
├── test_covid_analyzer.py      # Comprehensive test suite
├── README.md                    # This file
├── requirements.txt             # Python dependencies
└── data/                        # Data directory (not included)
    └── covid_data.csv          # Your COVID-19 dataset
```

## 📋 Data Format

The tool expects CSV data with the following columns:
- `Country,\nOther` - Country name
- `Total\nCases` - Total confirmed cases
- `Total\nDeaths` - Total deaths
- `Total\nRecovered` - Total recoveries

### Example Data Structure
```csv
Country,
Other,Total
Cases,Total
Deaths,Total
Recovered
USA,50000000,1000000,40000000
India,45000000,500000,42000000
Brazil,35000000,700000,30000000
```

## 🛠️ Technical Stack

- **Language**: Python 3.6+
- **Data Processing**: Pandas, NumPy
- **Visualization**: Matplotlib, Seaborn
- **Testing**: PyTest
- **Code Quality**: PEP 8 compliant, Type hints

## 📚 Class Documentation

### `CovidDataAnalyzer`

Main class for COVID-19 data analysis and visualization.

**Methods:**
- `load_data(csv_file)` - Load data from CSV file
- `get_top_countries(n, metric)` - Get top N countries by metric
- `calculate_statistics(country_data)` - Calculate key statistics
- `plot_deaths_vs_recovered(n, save_path)` - Create comparison chart
- `plot_total_cases(n, save_path)` - Create total cases chart
- `plot_fatality_rate(n, save_path)` - Create fatality rate chart
- `generate_summary_report(n)` - Generate text report

## 🎓 Educational Value

This project demonstrates:
- Object-Oriented Programming (OOP) principles
- Data analysis with Pandas
- Data visualization with Matplotlib
- Statistical calculations
- Error handling and validation
- Unit testing best practices
- Clean code documentation

## 💡 Use Cases

- **Academic Research** - Analyze pandemic trends
- **Data Journalism** - Create compelling visualizations
- **Public Health** - Track outbreak progression
- **Education** - Learn data science techniques
- **Policy Analysis** - Compare country responses

## 🔄 Future Enhancements

- [ ] Time-series analysis and trends
- [ ] Interactive web dashboard
- [ ] Real-time data fetching from APIs
- [ ] Additional chart types (heatmaps, scatter plots)
- [ ] Export reports to PDF
- [ ] Vaccination data integration
- [ ] Regional/state-level analysis
- [ ] Predictive modeling

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 👤 Author

**Stacy Ebot**
- 🎓 Computer Science Student at Carleton University
- 🔐 Specializing in Cybersecurity
- 📊 Certified in Data Science
- GitHub: [@YOUR-USERNAME](https://github.com/YOUR-USERNAME)
- LinkedIn: [staceyebot](https://linkedin.com/in/staceyebot-3a44342b4)

## 📄 License

This project is open source and available under the MIT License.

## 🙏 Acknowledgments

- Data analysis techniques learned through Data Science certification
- Visualization best practices from Matplotlib documentation
- Testing patterns from PyTest community

---

**⭐ If you find this project helpful, please consider giving it a star!**

**📧 Questions or suggestions? Feel free to open an issue or reach out!**
