"""
Tests for COVID-19 Data Analyzer
Author: Stacy Ebot
"""

import pytest
import pandas as pd
import numpy as np
from covid_analyzer import CovidDataAnalyzer


class TestCovidDataAnalyzer:
    """Test suite for CovidDataAnalyzer class."""
    
    @pytest.fixture
    def sample_data(self):
        """Create sample COVID-19 data for testing."""
        data = {
            'Country,\nOther': ['USA', 'India', 'Brazil', 'UK', 'Russia'],
            'Total\nCases': [50000000, 45000000, 35000000, 25000000, 20000000],
            'Total\nDeaths': [1000000, 500000, 700000, 200000, 400000],
            'Total\nRecovered': [40000000, 42000000, 30000000, 23000000, 18000000]
        }
        return pd.DataFrame(data)
    
    @pytest.fixture
    def analyzer_with_data(self, sample_data):
        """Create analyzer pre-loaded with sample data."""
        analyzer = CovidDataAnalyzer()
        analyzer.data = sample_data
        return analyzer
    
    # Initialization Tests
    def test_analyzer_initialization(self):
        """Test analyzer initializes correctly."""
        analyzer = CovidDataAnalyzer()
        assert analyzer is not None
        assert isinstance(analyzer, CovidDataAnalyzer)
        assert analyzer.data is None
    
    def test_analyzer_initialization_with_data(self, tmp_path):
        """Test analyzer can be initialized with CSV file."""
        # Create a temporary CSV file
        csv_file = tmp_path / "test_data.csv"
        sample_data = pd.DataFrame({
            'Country,\nOther': ['USA'],
            'Total\nCases': [100000],
            'Total\nDeaths': [2000],
            'Total\nRecovered': [95000]
        })
        sample_data.to_csv(csv_file, index=False)
        
        analyzer = CovidDataAnalyzer(str(csv_file))
        assert analyzer.data is not None
        assert len(analyzer.data) == 1
    
    # Data Loading Tests
    def test_load_data_success(self, tmp_path):
        """Test successful data loading."""
        csv_file = tmp_path / "test_data.csv"
        sample_data = pd.DataFrame({
            'Country,\nOther': ['USA', 'India'],
            'Total\nCases': [100000, 80000],
            'Total\nDeaths': [2000, 1500],
            'Total\nRecovered': [95000, 75000]
        })
        sample_data.to_csv(csv_file, index=False)
        
        analyzer = CovidDataAnalyzer()
        result = analyzer.load_data(str(csv_file))
        
        assert result is not None
        assert isinstance(result, pd.DataFrame)
        assert len(result) == 2
    
    def test_load_data_file_not_found(self):
        """Test loading non-existent file returns None."""
        analyzer = CovidDataAnalyzer()
        result = analyzer.load_data("nonexistent_file.csv")
        assert result is None
    
    # Top Countries Tests
    def test_get_top_countries_default(self, analyzer_with_data):
        """Test getting top countries with default parameters."""
        top = analyzer_with_data.get_top_countries()
        assert len(top) <= 10
        assert isinstance(top, pd.DataFrame)
    
    def test_get_top_countries_custom_n(self, analyzer_with_data):
        """Test getting specific number of top countries."""
        top_3 = analyzer_with_data.get_top_countries(n=3)
        assert len(top_3) == 3
        
        # Verify they're sorted by total cases
        assert top_3.iloc[0]['Total\nCases'] >= top_3.iloc[1]['Total\nCases']
    
    def test_get_top_countries_no_data_raises_error(self):
        """Test that getting top countries without data raises error."""
        analyzer = CovidDataAnalyzer()
        with pytest.raises(ValueError, match="No data loaded"):
            analyzer.get_top_countries()
    
    def test_get_top_countries_by_deaths(self, analyzer_with_data):
        """Test getting top countries sorted by deaths."""
        top = analyzer_with_data.get_top_countries(n=5, metric='Total\nDeaths')
        
        # USA should be first (1,000,000 deaths)
        assert top.iloc[0]['Country,\nOther'] == 'USA'
    
    # Statistics Calculation Tests
    def test_calculate_statistics_returns_dict(self, analyzer_with_data, sample_data):
        """Test that calculate_statistics returns a dictionary."""
        stats = analyzer_with_data.calculate_statistics(sample_data)
        assert isinstance(stats, dict)
    
    def test_calculate_statistics_empty_data(self, analyzer_with_data):
        """Test statistics calculation with empty DataFrame."""
        empty_df = pd.DataFrame()
        stats = analyzer_with_data.calculate_statistics(empty_df)
        assert stats == {}
    
    def test_calculate_statistics_values(self, analyzer_with_data, sample_data):
        """Test that statistics are calculated correctly."""
        stats = analyzer_with_data.calculate_statistics(sample_data)
        
        # Verify expected keys exist
        assert 'total_cases' in stats
        assert 'total_deaths' in stats
        assert 'total_recovered' in stats
        assert 'avg_deaths_per_country' in stats
        assert 'fatality_rate' in stats
        
        # Verify calculations
        assert stats['total_cases'] == sample_data['Total\nCases'].sum()
        assert stats['total_deaths'] == sample_data['Total\nDeaths'].sum()
        assert stats['total_recovered'] == sample_data['Total\nRecovered'].sum()
    
    def test_fatality_rate_calculation(self, analyzer_with_data, sample_data):
        """Test fatality rate is calculated correctly."""
        stats = analyzer_with_data.calculate_statistics(sample_data)
        
        expected_rate = (stats['total_deaths'] / stats['total_cases']) * 100
        assert abs(stats['fatality_rate'] - expected_rate) < 0.01
    
    # Summary Report Tests
    def test_generate_summary_report_no_data(self):
        """Test report generation without data."""
        analyzer = CovidDataAnalyzer()
        report = analyzer.generate_summary_report()
        assert report == "No data loaded."
    
    def test_generate_summary_report_returns_string(self, analyzer_with_data):
        """Test that summary report returns a string."""
        report = analyzer_with_data.generate_summary_report()
        assert isinstance(report, str)
        assert len(report) > 0
    
    def test_summary_report_contains_key_info(self, analyzer_with_data):
        """Test that summary report contains expected information."""
        report = analyzer_with_data.generate_summary_report(n=5)
        
        # Check for key sections
        assert "COVID-19 DATA ANALYSIS SUMMARY" in report
        assert "Top" in report
        assert "OVERALL STATISTICS" in report
        assert "Total Cases:" in report
        assert "Total Deaths:" in report
        assert "Fatality Rate:" in report
    
    def test_summary_report_includes_countries(self, analyzer_with_data):
        """Test that summary report includes country names."""
        report = analyzer_with_data.generate_summary_report(n=5)
        
        # Check that country names appear in report
        assert "USA" in report
        assert "India" in report
    
    # Plotting Tests (testing that methods don't crash)
    def test_plot_deaths_vs_recovered_no_crash(self, analyzer_with_data, tmp_path):
        """Test that deaths vs recovered plot doesn't crash."""
        save_path = tmp_path / "test_plot.png"
        try:
            analyzer_with_data.plot_deaths_vs_recovered(n=5, save_path=str(save_path))
            # If we get here without exception, test passes
            assert True
        except Exception as e:
            pytest.fail(f"Plotting raised exception: {e}")
    
    def test_plot_total_cases_no_crash(self, analyzer_with_data, tmp_path):
        """Test that total cases plot doesn't crash."""
        save_path = tmp_path / "test_plot.png"
        try:
            analyzer_with_data.plot_total_cases(n=5, save_path=str(save_path))
            assert True
        except Exception as e:
            pytest.fail(f"Plotting raised exception: {e}")
    
    def test_plot_fatality_rate_no_crash(self, analyzer_with_data, tmp_path):
        """Test that fatality rate plot doesn't crash."""
        save_path = tmp_path / "test_plot.png"
        try:
            analyzer_with_data.plot_fatality_rate(n=5, save_path=str(save_path))
            assert True
        except Exception as e:
            pytest.fail(f"Plotting raised exception: {e}")
    
    def test_plotting_without_data_raises_error(self):
        """Test that plotting without data raises appropriate error."""
        analyzer = CovidDataAnalyzer()
        
        with pytest.raises(ValueError, match="No data loaded"):
            analyzer.plot_deaths_vs_recovered()
        
        with pytest.raises(ValueError, match="No data loaded"):
            analyzer.plot_total_cases()
        
        with pytest.raises(ValueError, match="No data loaded"):
            analyzer.plot_fatality_rate()
    
    # Integration Tests
    def test_full_workflow(self, tmp_path):
        """Test complete workflow from loading to analysis."""
        # Create test data file
        csv_file = tmp_path / "covid_data.csv"
        test_data = pd.DataFrame({
            'Country,\nOther': ['USA', 'India', 'Brazil'],
            'Total\nCases': [50000000, 45000000, 35000000],
            'Total\nDeaths': [1000000, 500000, 700000],
            'Total\nRecovered': [40000000, 42000000, 30000000]
        })
        test_data.to_csv(csv_file, index=False)
        
        # Load and analyze
        analyzer = CovidDataAnalyzer(str(csv_file))
        assert analyzer.data is not None
        
        # Get top countries
        top = analyzer.get_top_countries(n=2)
        assert len(top) == 2
        
        # Calculate statistics
        stats = analyzer.calculate_statistics(top)
        assert stats['total_cases'] > 0
        
        # Generate report
        report = analyzer.generate_summary_report(n=2)
        assert "USA" in report


# Run tests with: pytest test_covid_analyzer.py -v
