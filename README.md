Multiple Linear Regression Analysis of Vessel Length
A Python-based statistical analysis project that uses Multiple Linear
Regression (MLR) to investigate the relationship between Salinity,
pH, and Vessel Length. The script fits an Ordinary Least Squares
(OLS) regression model, reports model diagnostics and coefficient
statistics, exports the results to CSV, and creates a 3D
regression-surface plot.
Project objectives
- Examine the association of salinity and pH with vessel length.
- Fit a multiple linear regression model using statsmodels.
- Evaluate model fit and statistical significance.
- Calculate Variance Inflation Factor (VIF) values to assess
  multicollinearity among predictors.
- Export model statistics and regression coefficients to a CSV file.
- Visualize observed data and the fitted regression surface in three
  dimensions.
Model
The script fits the following model:
\[
`\beta`{=tex}\_1(`\text{Salinity}`{=tex}) +
`\beta`{=tex}\_2(`\text{pH}`{=tex}) + `\varepsilon`{=tex} 
\]
Where:
- (\beta{=tex}_0) is the intercept.
- (\beta{=tex}_1) is the coefficient for salinity.
- (\beta{=tex}_2) is the coefficient for pH.
- (\varepsilon{=tex}) is the error term.
Repository structure
.
├── 1.py
├── 1.csv                  # Input dataset (add this file)
├── mlr_all_statistics.csv # Generated statistical output
└── 1 pic mlr_3d_plot.png  # Generated 3D regression plot
The CSV dataset is not included with the script. Add your own dataset
locally; do not upload confidential or restricted data to a public
repository.
Requirements
- Python 3.9 or later
- NumPy
- pandas
- Matplotlib
- statsmodels
The script also imports csv and uses Python's built-in CSV
functionality.
Installation
Clone the repository:
git clone https://github.com/YOUR-USERNAME/YOUR-REPOSITORY.git
cd YOUR-REPOSITORY
Create and activate a virtual environment (recommended):
python -m venv .venv
On macOS/Linux:
source .venv/bin/activate
On Windows:
.venv\Scripts\activate
Install the dependencies:
pip install numpy pandas matplotlib statsmodels
Input dataset
The script reads a CSV file and expects these three column names:

  Column            Description                  Role
  Salinity        Salinity measurements        Predictor
pH              pH measurements              Predictor
Vessel length   Vessel length measurements   Response variable

Column names are stripped of leading and trailing whitespace. Rows with
missing values in any of these three columns are removed before fitting
the model.
Important: update the input file path
The current script contains a computer-specific file path:
df = pd.read_csv('/Volumes/EVM ssd/Linear Regrassion/DATA/1.csv')
For a portable GitHub project, place the dataset in the repository and
change this line to:
df = pd.read_csv('1.csv')
Alternatively, use a data/ directory and update the path to
data/1.csv.
Run the analysis
After placing the input CSV file in the expected location, run:
python 1.py
The script fits the OLS model, prints the model statistics and full
statsmodels summary, saves the statistical results, and displays the
3D plot.
Statistical analyses performed
1. Multiple Linear Regression (OLS)
The model estimates the independent linear associations of salinity and
pH with vessel length.
2. Regression coefficient statistics
For the intercept and each predictor, the script reports:
- Regression coefficient
- Standard error
- t-statistic
- p-value
- Lower and upper limits of the 95% confidence interval
- Variance Inflation Factor (VIF)
- Statistical significance indicator
Significance notation used by the script:

  Symbol   p-value
  ***    p < 0.001
**     p < 0.01
*      p < 0.05
ns     p ≥ 0.05
3. Model performance statistics
The script reports:
- Number of observations
- R-squared
- Adjusted R-squared
- F-statistic and its p-value
- Model and residual degrees of freedom
- Residual standard error
- Residual mean squared error
- Log-likelihood
- Akaike Information Criterion (AIC)
- Bayesian Information Criterion (BIC)
4. Multicollinearity assessment
VIF is calculated for each predictor. The intercept's VIF is left blank
because it is not meaningful for this assessment.

The script prints the following rough interpretation guide:
- VIF around 1: little or no multicollinearity.
- VIF greater than 5: possible moderate multicollinearity.
- VIF greater than 10: possible severe multicollinearity.
These are guidelines rather than universal cut-offs.
5. 3D regression visualization
A 3D surface is generated using a grid of salinity and pH values. The
plot displays:
- Salinity on the X-axis
- pH on the Y-axis
- Vessel length on the Z-axis
- The fitted regression surface
- Observed data points
- R-squared, adjusted R-squared, F-statistic, and residual degrees of
  freedom in the title
Output files
After successful execution, the script generates:
  Output                              Description
  mlr_all_statistics.csv            Model summary and regression
coefficient statistics, including
95% confidence intervals and VIF
1 pic mlr_3d_plot.png             3D regression surface plot
The statistical results are also printed in the terminal, including the
full OLS summary.
Interpretation and limitations
- Regression coefficients describe the estimated change in vessel
  length associated with a one-unit increase in a predictor, holding
  the other predictor constant.
- Statistical association does not by itself establish causation.
- OLS inference depends on appropriate model assumptions, including
  linearity, independent errors, and suitable residual behaviour.
  Check residual diagnostics before drawing strong conclusions.
- VIF assesses collinearity among predictors; it does not establish
  that the overall model is valid.
- The analysis uses complete cases for the three required variables,
  so observations with missing values are excluded.
- The 3D surface visualizes the fitted model; it does not replace
  model diagnostics or validation.
Technologies used
- Python --- programming language
- NumPy --- numerical operations and grid generation
- pandas --- data loading and tabular processing
- statsmodels --- OLS regression and statistical inference
- Matplotlib --- 3D visualization and figure export
