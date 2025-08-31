import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import os
from datetime import datetime

# Load the dataset
df = pd.read_csv('HAICViz_-_MuGSI_20250831.csv')

def plot_trends(topic, viewby):
    """
    Plot CRAB and CRE trends over time for a selected Topic and Viewby
    using black and white line styles for distinction.
    """
    # Filter data for the selected topic and viewby
    filtered_df = df[(df['Topic'] == topic) & (df['Viewby'] == viewby)]
    
    # Create figure
    fig = plt.figure(figsize=(12, 8))
    
    # Define distinct black and white line styles
    # Format: (linestyle, linewidth, marker, markerfacecolor)
    line_styles = [
        ('-', 2.5, 'o', 'white'),     # Bold solid line with white circle
        ('--', 2.5, 's', 'white'),    # Bold dashed line with white square
        (':', 2.5, '^', 'white'),     # Bold dotted line with white triangle
        ('-.', 2.5, 'D', 'white'),    # Bold dash-dot line with white diamond
        ('-', 1.0, 'o', 'black'),     # Thin solid line with black circle
        ('--', 1.0, 's', 'black'),    # Thin dashed line with black square
        (':', 1.0, '^', 'black'),     # Thin dotted line with black triangle
        ('-.', 1.0, 'D', 'black'),    # Thin dash-dot line with black diamond
    ]
    
    # Case for Age - plot all age groups
    if viewby == "Age":
        # Get unique age groups
        age_groups = filtered_df['Series'].unique().tolist()
        
        # Plot data for each combination of organism and age group
        line_index = 0
        for organism in ['CRAB', 'CRE']:
            for age_group in age_groups:
                if line_index >= len(line_styles):
                    break
                    
                ls, lw, marker, mfc = line_styles[line_index]
                
                data = filtered_df[(filtered_df['Organism'] == organism) & (filtered_df['Series'] == age_group)]
                if not data.empty:
                    years = [int(year) for year in data['YearName']]
                    values = data['Value'].tolist()
                    plt.plot(years, values, color='black', linestyle=ls, linewidth=lw, 
                             label=f'{organism} - {age_group}', marker=marker, 
                             markerfacecolor=mfc, markersize=8, markeredgecolor='black')
                    line_index += 1
        
        plt.title(f"{topic} by Year and Age Group")
    
    # Case for Sex - plot both Male and Female
    elif viewby == "Sex":
        # Get data for each combination of organism and sex
        line_index = 0
        for organism in ['CRAB', 'CRE']:
            for sex in ['Male', 'Female']:
                ls, lw, marker, mfc = line_styles[line_index]
                
                data = filtered_df[(filtered_df['Organism'] == organism) & (filtered_df['Series'] == sex)]
                if not data.empty:
                    years = [int(year) for year in data['YearName']]
                    values = data['Value'].tolist()
                    plt.plot(years, values, color='black', linestyle=ls, linewidth=lw, 
                             label=f'{organism} - {sex}', marker=marker, 
                             markerfacecolor=mfc, markersize=8, markeredgecolor='black')
                    line_index += 1
        
        plt.title(f"{topic} by Year and Sex")
    
    # Case for Culture source - show all sources
    elif viewby == "Culture source":
        # Get unique culture sources
        sources = filtered_df['Series'].unique().tolist()
        
        # Plot data for each combination of organism and source
        line_index = 0
        for organism in ['CRAB', 'CRE']:
            for source in sources:
                if line_index >= len(line_styles):
                    break
                    
                ls, lw, marker, mfc = line_styles[line_index]
                
                data = filtered_df[(filtered_df['Organism'] == organism) & (filtered_df['Series'] == source)]
                if not data.empty:
                    years = [int(year) for year in data['YearName']]
                    values = data['Value'].tolist()
                    plt.plot(years, values, color='black', linestyle=ls, linewidth=lw, 
                             label=f'{organism} - {source}', marker=marker, 
                             markerfacecolor=mfc, markersize=8, markeredgecolor='black')
                    line_index += 1
        
        plt.title(f"{topic} by Year and Culture Source")
        
    # Case for All cases
    elif viewby == "All cases":
        # Get data for each organism
        line_index = 0
        for organism in ['CRAB', 'CRE']:
            ls, lw, marker, mfc = line_styles[line_index]
            
            data = filtered_df[filtered_df['Organism'] == organism]
            if not data.empty:
                years = [int(year) for year in data['YearName']]
                values = data['Value'].tolist()
                plt.plot(years, values, color='black', linestyle=ls, linewidth=lw, 
                         label=organism, marker=marker, 
                         markerfacecolor=mfc, markersize=8, markeredgecolor='black')
                line_index += 1
        
        plt.title(f"{topic} by Year")
    
    plt.xlabel("Year")
    plt.ylabel(topic)
    plt.grid(True, linestyle='--', alpha=0.4)
    plt.legend(bbox_to_anchor=(1.05, 1), loc='upper left')
    plt.tight_layout()
    
    # Create filename based on the selected options and timestamp
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"{topic.replace(' ', '_')}_{viewby.replace(' ', '_')}_{timestamp}.png"
    
    # Save the figure
    plt.savefig(filename, dpi=300, bbox_inches='tight')
    print(f"Figure saved to: {filename}")
    
    plt.show()
    return fig

# Main execution
print("Available Topics:")
print("1. Case Rates")
print("2. Death Rates")
topic_choice = int(input("Select Topic (1-2): "))
topic = "Case Rates" if topic_choice == 1 else "Death Rates"

print("\nAvailable Viewby options:")
print("1. All cases")
print("2. Age")
print("3. Culture source")
print("4. Sex")
viewby_options = ["All cases", "Age", "Culture source", "Sex"]
viewby_choice = int(input("Select Viewby option (1-4): "))
viewby = viewby_options[viewby_choice-1]

# Generate the plot and save it automatically
plot_trends(topic, viewby)
