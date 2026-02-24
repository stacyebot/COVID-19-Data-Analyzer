"""
COVID-19 Data Visualization Tool
Analyzes and visualizes COVID-19 statistics for top affected countries
Author: Stacy Ebot
"""

import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import seaborn as sns


class CovidDataAnalyzer:
    """Analyze and visualize COVID-19 data."""
    
    def __init__(self, csv_file=None):
        """
        Initialize the analyzer with data.
        
        Args:
            csv_file (str): Path to COVID-19 data CSV file
        """
        self.data = None
        if csv_file:
            self.load_data(csv_file)
    
    def load_data(self, csv_file):
        """
        Load COVID-19 data from CSV file.
        
        Args:
            csv_file (str): Path to CSV file
        
        Returns:
            pd.DataFrame: Loaded data
        """
        try:
            self.data = pd.read_csv(csv_file)
            print(f"✓ Successfully loaded data: {len(self.data)} countries")
            return self.data
        except FileNotFoundError:
            print(f"Error: File '{csv_file}' not found")
            return None
        except Exception as e:
            print(f"Error loading data: {e}")
            return None
    
    def get_top_countries(self, n=10, metric='Total\nCases'):
        """
        Get top N countries by specified metric.
        
        Args:
            n (int): Number of countries to return
            metric (str): Column name to sort by
        
        Returns:
            pd.DataFrame: Top N countries
        """
        if self.data is None:
            raise ValueError("No data loaded. Call load_data() first.")
        
        return self.data.nlargest(n, metric)
    
    def calculate_statistics(self, country_data):
        """
        Calculate key statistics for the data.
        
        Args:
            country_data (pd.DataFrame): Country data
        
        Returns:
            dict: Statistics dictionary
        """
        if country_data.empty:
            return {}
        
        stats = {
            'total_cases': country_data['Total\nCases'].sum(),
            'total_deaths': country_data['Total\nDeaths'].sum(),
            'total_recovered': country_data['Total\nRecovered'].sum(),
            'avg_deaths_per_country': country_data['Total\nDeaths'].mean(),
            'avg_cases_per_country': country_data['Total\nCases'].mean(),
        }
        
        # Calculate fatality rate if possible
        if stats['total_cases'] > 0:
            stats['fatality_rate'] = (stats['total_deaths'] / stats['total_cases']) * 100
        
        return stats
    
    def plot_deaths_vs_recovered(self, n=10, save_path=None):
        """
        Create bar chart comparing deaths vs recovered for top countries.
        
        Args:
            n (int): Number of top countries to display
            save_path (str): Optional path to save the figure
        """
        if self.data is None:
            raise ValueError("No data loaded. Call load_data() first.")
        
        top_countries = self.get_top_countries(n)
        
        # Create figure
        plt.figure(figsize=(12, 8))
        
        # Set bar width and positions
        bar_width = 0.35
        index = np.arange(len(top_countries))
        
        # Plot bars
        plt.bar(index, top_countries['Total\nDeaths'], bar_width, 
                label='Total Deaths', color='#e74c3c', alpha=0.8)
        plt.bar(index + bar_width, top_countries['Total\nRecovered'], bar_width, 
                label='Total Recovered', color='#2ecc71', alpha=0.8)
        
        # Formatting
        plt.xlabel('Country', fontsize=12, fontweight='bold')
        plt.ylabel('Number of Cases', fontsize=12, fontweight='bold')
        plt.title(f'COVID-19: Total Deaths vs Total Recovered (Top {n} Countries)', 
                 fontsize=14, fontweight='bold')
        
        # X-axis labels
        plt.xticks(index + bar_width / 2, top_countries['Country,\nOther'], 
                  rotation=45, ha='right', fontsize=10)
        
        # Add legend and grid
        plt.legend(fontsize=10)
        plt.grid(axis='y', alpha=0.3, linestyle='--')
        plt.tight_layout()
        
        # Save or show
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
            print(f"✓ Figure saved to {save_path}")
        else:
            plt.show()
    
    def plot_total_cases(self, n=10, save_path=None):
        """
        Create bar chart of total cases for top countries.
        
        Args:
            n (int): Number of top countries to display
            save_path (str): Optional path to save the figure
        """
        if self.data is None:
            raise ValueError("No data loaded. Call load_data() first.")
        
        top_countries = self.get_top_countries(n)
        
        plt.figure(figsize=(12, 6))
        
        # Create bar plot
        plt.bar(range(len(top_countries)), top_countries['Total\nCases'], 
                color='#3498db', alpha=0.8)
        
        # Formatting
        plt.xlabel('Country', fontsize=12, fontweight='bold')
        plt.ylabel('Total Cases', fontsize=12, fontweight='bold')
        plt.title(f'COVID-19: Total Cases (Top {n} Countries)', 
                 fontsize=14, fontweight='bold')
        plt.xticks(range(len(top_countries)), top_countries['Country,\nOther'], 
                  rotation=45, ha='right', fontsize=10)
        plt.grid(axis='y', alpha=0.3, linestyle='--')
        plt.tight_layout()
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
            print(f"✓ Figure saved to {save_path}")
        else:
            plt.show()
    
    def plot_fatality_rate(self, n=10, save_path=None):
        """
        Create bar chart showing fatality rate by country.
        
        Args:
            n (int): Number of countries to display
            save_path (str): Optional path to save the figure
        """
        if self.data is None:
            raise ValueError("No data loaded. Call load_data() first.")
        
        top_countries = self.get_top_countries(n)
        
        # Calculate fatality rate
        top_countries = top_countries.copy()
        top_countries['Fatality_Rate'] = (
            top_countries['Total\nDeaths'] / top_countries['Total\nCases'] * 100
        )
        
        plt.figure(figsize=(12, 6))
        
        # Create bar plot
        plt.bar(range(len(top_countries)), top_countries['Fatality_Rate'], 
                color='#e67e22', alpha=0.8)
        
        # Formatting
        plt.xlabel('Country', fontsize=12, fontweight='bold')
        plt.ylabel('Fatality Rate (%)', fontsize=12, fontweight='bold')
        plt.title(f'COVID-19: Fatality Rate (Top {n} Countries by Cases)', 
                 fontsize=14, fontweight='bold')
        plt.xticks(range(len(top_countries)), top_countries['Country,\nOther'], 
                  rotation=45, ha='right', fontsize=10)
        plt.grid(axis='y', alpha=0.3, linestyle='--')
        plt.tight_layout()
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
            print(f"✓ Figure saved to {save_path}")
        else:
            plt.show()
    
    def generate_summary_report(self, n=10):
        """
        Generate a text summary report of the data.
        
        Args:
            n (int): Number of countries to analyze
        
        Returns:
            str: Formatted summary report
        """
        if self.data is None:
            return "No data loaded."
        
        top_countries = self.get_top_countries(n)
        stats = self.calculate_statistics(top_countries)
        
        report = []
        report.append("="*60)
        report.append("COVID-19 DATA ANALYSIS SUMMARY")
        report.append("="*60)
        report.append(f"\nTop {n} Countries by Total Cases\n")
        report.append("-"*60)
        
        for idx, row in top_countries.iterrows():
            country_col = 'Country,\nOther'
            cases_col = 'Total\nCases'
            report.append(f"{row[country_col]:20} Cases: {row[cases_col]:>12,}")
        
        report.append("\n" + "-"*60)
        report.append("OVERALL STATISTICS (Top Countries)")
        report.append("-"*60)
        report.append(f"Total Cases:          {stats['total_cases']:>15,}")
        report.append(f"Total Deaths:         {stats['total_deaths']:>15,}")
        report.append(f"Total Recovered:      {stats['total_recovered']:>15,}")
        report.append(f"Average Deaths/Country: {stats['avg_deaths_per_country']:>13,.0f}")
        report.append(f"Fatality Rate:        {stats.get('fatality_rate', 0):>14.2f}%")
        report.append("="*60)
        
        return "\n".join(report)


def main():
    """Main function to demonstrate the analyzer."""
    print("\n" + "="*60)
    print("COVID-19 DATA VISUALIZATION TOOL")
    print("="*60 + "\n")
    
    # Initialize analyzer
    analyzer = CovidDataAnalyzer()
    
    # Prompt for data file
    csv_file = input("Enter path to COVID-19 CSV file (or press Enter for 'covid_data.csv'): ").strip()
    if not csv_file:
        csv_file = "covid_data.csv"
    
    # Load data
    if analyzer.load_data(csv_file) is None:
        print("\nFailed to load data. Exiting.")
        return
    
    # Display menu
    while True:
        print("\n" + "-"*60)
        print("VISUALIZATION OPTIONS")
        print("-"*60)
        print("1. Deaths vs Recovered (Bar Chart)")
        print("2. Total Cases by Country")
        print("3. Fatality Rate Comparison")
        print("4. Generate Summary Report")
        print("5. Exit")
        print("-"*60)
        
        choice = input("Enter your choice (1-5): ").strip()
        
        if choice == '1':
            n = int(input("How many countries to display? (default 10): ").strip() or "10")
            analyzer.plot_deaths_vs_recovered(n=n)
        
        elif choice == '2':
            n = int(input("How many countries to display? (default 10): ").strip() or "10")
            analyzer.plot_total_cases(n=n)
        
        elif choice == '3':
            n = int(input("How many countries to display? (default 10): ").strip() or "10")
            analyzer.plot_fatality_rate(n=n)
        
        elif choice == '4':
            n = int(input("How many countries to analyze? (default 10): ").strip() or "10")
            report = analyzer.generate_summary_report(n=n)
            print("\n" + report)
        
        elif choice == '5':
            print("\nThank you for using COVID-19 Data Visualization Tool!")
            break
        
        else:
            print("\nInvalid choice. Please enter 1-5.")


if __name__ == "__main__":
    main()
