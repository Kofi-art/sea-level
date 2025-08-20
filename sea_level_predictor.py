import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress

def draw_plot():
    # Read data from file
    df = pd.read_csv("epa-sea-level.csv")
    csiro = df["CSIRO Adjusted Sea Level"]
    year = df["Year"]
    year2 = df[df["Year"] >= 2000]
    
    slope, intercept, r_value, p_value, std_err = linregress(df["Year"], df["CSIRO Adjusted Sea Level"])
    slope1, intercept1, r_value1, p_value1, std_err1 = linregress(year2["Year"], year2["CSIRO Adjusted Sea Level"])
    xfit = xfit = range(year.min(), 2051)
    yfit = slope * xfit + intercept
    x_new = range(2000, 2051)
    y_new = slope1 * x_new + intercept1

    # Create scatter plot
    plt.figure(figsize=(20, 8))
    plt.scatter(year, csiro)    
    
    # Create first line of best fit
    plt.plot(xfit, yfit)

    # Create second line of best fit

    plt.plot(x_new, y_new)

    # Add labels and title
    plt.xlabel("Year")
    plt.ylabel("Sea Level (inches)")
    plt.title("Rise in Sea Level")

    
    # Save plot and return data for testing (DO NOT MODIFY)
    plt.savefig('sea_level_plot.png')
    return plt.gca()