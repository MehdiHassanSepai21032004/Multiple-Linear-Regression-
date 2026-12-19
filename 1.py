import csv
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import statsmodels.api as sm
from statsmodels.stats.outliers_influence import variance_inflation_factor
from matplotlib.colors import LinearSegmentedColormap

# ── 1. Load Data ─────────────────────────────────────────────────────────────
df = pd.read_csv('/Volumes/EVM ssd/Linear Regrassion/DATA/1.csv')
df.columns = df.columns.str.strip()

# Drop rows with missing values in the columns we need
df = df.dropna(subset=['Salinity', 'pH', 'Vessel length'])

X = df[['Salinity', 'pH']]
y = df['Vessel length']

# ── 2. Fit Multiple Linear Regression (statsmodels OLS) ──────────────────────
X_sm = sm.add_constant(X)            # adds 'const' (intercept) column
ols_model = sm.OLS(y, X_sm).fit()

# ── 3. Collect all statistics ────────────────────────────────────────────────
conf_int = ols_model.conf_int(alpha=0.05)   # 95% confidence interval

# VIF for each predictor (the intercept's VIF is not meaningful, so left blank)
vif = {}
for i, col in enumerate(X_sm.columns):
    vif[col] = np.nan if col == 'const' else variance_inflation_factor(X_sm.values, i)

coef_table = pd.DataFrame({
    'Coefficient': ols_model.params,
    'Std Error':   ols_model.bse,
    't-value':     ols_model.tvalues,
    'p-value':     ols_model.pvalues,
    'CI 2.5%':     conf_int[0],
    'CI 97.5%':    conf_int[1],
    'VIF':         pd.Series(vif),
})
coef_table.index = ['Intercept', 'Salinity', 'pH']


def stars(p):
    return '***' if p < 0.001 else '**' if p < 0.01 else '*' if p < 0.05 else 'ns'


coef_table['Significance'] = coef_table['p-value'].apply(stars)

model_stats = [
    ('Observations (n)',               int(ols_model.nobs)),
    ('R-squared',                      ols_model.rsquared),
    ('Adjusted R-squared',             ols_model.rsquared_adj),
    ('Model F-statistic',              ols_model.fvalue),
    ('F-statistic p-value',            ols_model.f_pvalue),
    ('Model degrees of freedom',       int(ols_model.df_model)),
    ('Residual degrees of freedom',    int(ols_model.df_resid)),
    ('Residual standard error',        np.sqrt(ols_model.mse_resid)),
    ('Mean squared error (residual)',  ols_model.mse_resid),
    ('Log-likelihood',                 ols_model.llf),
    ('AIC',                            ols_model.aic),
    ('BIC',                            ols_model.bic),
]

# ── 4. Save ALL statistics into one CSV file ─────────────────────────────────
csv_path = 'mlr_all_statistics.csv'
with open(csv_path, 'w', newline='') as f:
    w = csv.writer(f)

    w.writerow(['MODEL SUMMARY'])
    w.writerow(['Statistic', 'Value'])
    for name, value in model_stats:
        w.writerow([name, value])

    w.writerow([])   # blank separator row

    w.writerow(['REGRESSION COEFFICIENTS (95% Confidence Interval)'])
    w.writerow(['Term'] + list(coef_table.columns))
    for term, row in coef_table.iterrows():
        w.writerow([term] + ['' if (isinstance(v, float) and np.isnan(v)) else v
                             for v in row.values])

print(f"All statistics saved to: {csv_path}")

# ── 5. Print results ─────────────────────────────────────────────────────────
print("=" * 100)
print("   Multiple Linear Regression Results  (Vessel length ~ Salinity + pH)")
print("=" * 100)

print("\nMODEL SUMMARY")
print("-" * 100)
for name, value in model_stats:
    print(f"  {name:<32}: {value:.6g}" if isinstance(value, float) else f"  {name:<32}: {value}")

print("\nREGRESSION COEFFICIENTS (95% Confidence Interval)")
print("-" * 100)
print(f"{'Term':<12}{'Coef':>12}{'Std Err':>12}{'t-value':>12}{'p-value':>12}"
      f"{'CI 2.5%':>12}{'CI 97.5%':>12}{'VIF':>10}   Sig")
print("-" * 100)
for term, row in coef_table.iterrows():
    vif_txt = '—' if np.isnan(row['VIF']) else f"{row['VIF']:.3f}"
    print(f"{term:<12}{row['Coefficient']:>12.4f}{row['Std Error']:>12.4f}"
          f"{row['t-value']:>12.4f}{row['p-value']:>12.4g}"
          f"{row['CI 2.5%']:>12.4f}{row['CI 97.5%']:>12.4f}{vif_txt:>10}   {row['Significance']}")
print("-" * 100)
print("  Significance: *** p<0.001  ** p<0.01  * p<0.05  ns = not significant")
print("  VIF guide   : ~1 = no collinearity | >5 = moderate | >10 = severe")
print("=" * 100)

print("\nFULL STATSMODELS SUMMARY")
print(ols_model.summary())

# ── 6. Create Mesh Grid for Regression Surface ───────────────────────────────
sal_range = np.linspace(df['Salinity'].min(), df['Salinity'].max(), 40)
ph_range  = np.linspace(df['pH'].min(),       df['pH'].max(),       40)
sal_grid, ph_grid = np.meshgrid(sal_range, ph_range)

grid_X = np.column_stack([
    np.ones(sal_grid.size),   # intercept column
    sal_grid.ravel(),
    ph_grid.ravel(),
])
Z = ols_model.predict(grid_X).reshape(sal_grid.shape)

# ── 7. Cyan-to-Magenta Colormap ──────────────────────────────────────────────
cyan_magenta = LinearSegmentedColormap.from_list(
    'cyan_magenta', ['#00FFFF', '#8A2BE2', '#FF00FF'], N=256
)

# ── 8. Plot ──────────────────────────────────────────────────────────────────
fig = plt.figure(figsize=(10, 7))
ax = fig.add_subplot(111, projection='3d')

# Regression surface
surf = ax.plot_surface(
    sal_grid, ph_grid, Z,
    cmap=cyan_magenta, alpha=0.75, edgecolor='none'
)

# Scatter data points
ax.scatter(
    df['Salinity'], df['pH'], y,
    color='royalblue', s=60, depthshade=True, label='Observed Data'
)

# Labels & title
ax.set_xlabel('Salinity',      labelpad=10, fontsize=11)
ax.set_ylabel('pH',            labelpad=10, fontsize=11)
ax.set_zlabel('Vessel Length', labelpad=10, fontsize=11)
ax.set_title(
    f'Multiple Linear Regression\n'
    f'R² = {ols_model.rsquared:.3f}  |  Adj. R² = {ols_model.rsquared_adj:.3f}  |  '
    f'F = {ols_model.fvalue:.2f} (p = {ols_model.f_pvalue:.3g})  |  '
    f'df resid = {int(ols_model.df_resid)}',
    fontsize=12, fontweight='bold', pad=15
)

fig.colorbar(surf, ax=ax, shrink=0.5, aspect=10, label='Predicted Vessel Length')
ax.view_init(elev=20, azim=225)
ax.legend(loc='upper right')

plt.tight_layout()
plt.savefig('1 pic mlr_3d_plot.png', dpi=150, bbox_inches='tight')
plt.show()