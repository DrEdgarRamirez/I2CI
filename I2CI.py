import scipy.stats as stats

def ci_i2(Q, df, alpha=0.05):
    I2 = max(0, (Q - df) / Q) * 100

    # Non-central chi-squared bounds
    lower_nc = stats.ncx2.ppf(alpha / 2, df, 0)
    upper_nc = stats.ncx2.ppf(1 - alpha / 2, df, 0)

    # I² bounds
    lower_I2 = max(0, (Q - upper_nc) / Q) * 100
    upper_I2 = max(0, (Q - lower_nc) / Q) * 100

    return round(lower_I2, 2), round(I2, 2), round(upper_I2, 2)

# Values from your plot
Q = #Chi2
df = #DF

ci = ci_i2(Q, df)
print(f"I²: {ci[1]}% (95% CI: {ci[0]}% to {ci[2]}%)")