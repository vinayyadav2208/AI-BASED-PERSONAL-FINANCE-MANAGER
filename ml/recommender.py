import pandas as pd

def generate_recommendations(df):
    recommendations = []
    
    # 1. High Spending Category
    cat_totals = df.groupby('category')['amount'].sum().sort_values(ascending=False)
    highest_cat = cat_totals.index[0]
    highest_amt = cat_totals.iloc[0]
    
    recommendations.append(f"Your highest spending category is **{highest_cat}** (₹{highest_amt:.2f}).")
    
    # 2. Reduction Suggestion
    if highest_cat == 'Food':
        reduction = highest_amt * 0.15
        recommendations.append(f"If you reduce food expenses by 15%, you can save approximately **₹{reduction:.2f}** per month.")
    elif highest_cat == 'Shopping':
        reduction = highest_amt * 0.20
        recommendations.append(f"Cutting back on impulse shopping could save you **₹{reduction:.2f}** monthly.")
        
    # 3. Budget Suggestion
    total_spent = df['amount'].sum()
    avg_monthly = total_spent / (df['date'].max() - df['date'].min()).days * 30
    recommendations.append(f"Your average monthly spending is **₹{avg_monthly:.2f}**. Try setting a budget of **₹{avg_monthly * 0.9:.2f}** to save 10%.")
    
    # 4. Anomaly Alert
    anomalies = df[df['amount'] > df['amount'].quantile(0.95)]
    if not anomalies.empty:
        recommendations.append(f"We detected {len(anomalies)} transactions that are significantly higher than your average. Review them in the Anomaly Detection tab.")

    return recommendations

if __name__ == "__main__":
    from preprocessing import preprocess_data
    df, _, _ = preprocess_data()
    recs = generate_recommendations(df)
    for r in recs: print("- " + r)
