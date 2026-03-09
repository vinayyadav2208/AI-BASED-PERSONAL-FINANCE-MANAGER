import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random
import os

def generate_synthetic_data(num_records=20000, output_path='data/finance_data.csv'):
    categories = {
        'Food': ['Groceries', 'Restaurant', 'Coffee Shop', 'Fast Food', 'Bakery'],
        'Transport': ['Uber', 'Gas Station', 'Train Ticket', 'Bus Fare', 'Parking'],
        'Shopping': ['Amazon', 'Clothing Store', 'Electronics', 'Mall', 'Target'],
        'Bills': ['Electricity Bill', 'Water Bill', 'Internet', 'Rent', 'Insurance'],
        'Entertainment': ['Netflix', 'Movie Theater', 'Gaming', 'Concert', 'Gym'],
        'Healthcare': ['Pharmacy', 'Doctor Visit', 'Dentist', 'Health Insurance', 'Vitamins'],
        'Others': ['Gifts', 'Subscription', 'Misc', 'Charity', 'Cash Withdrawal']
    }
    
    payment_methods = ['Debit Card', 'Credit Card', 'Cash', 'UPI', 'Bank Transfer']
    
    start_date = datetime.now() - timedelta(days=730) # 2 years of data
    
    data = []
    
    # Generate common recurring bills monthly
    for month_offset in range(24):
        current_month_date = start_date + timedelta(days=30 * month_offset)
        
        # Monthly Salary (Income)
        data.append({
            'date': current_month_date.replace(day=1).strftime('%Y-%m-%d'),
            'description': 'Monthly Salary',
            'category': 'Income',
            'amount': random.uniform(50000, 80000),
            'payment_method': 'Bank Transfer',
            'is_income': True
        })
        
        # Fixed Rent
        data.append({
            'date': current_month_date.replace(day=5).strftime('%Y-%m-%d'),
            'description': 'Monthly Rent',
            'category': 'Bills',
            'amount': random.uniform(15000, 20000),
            'payment_method': 'Bank Transfer',
            'is_income': False
        })

    # Generate random transactions
    for _ in range(num_records - len(data)):
        category = random.choice(list(categories.keys()))
        description = random.choice(categories[category])
        
        # Add some randomness to descriptions
        description = f"{description} {random.randint(1, 100)}"
        
        # Date logic
        random_days = random.randint(0, 720)
        txn_date = start_date + timedelta(days=random_days)
        
        # Amount logic based on category
        if category == 'Food':
            amount = random.uniform(100, 2000)
        elif category == 'Transport':
            amount = random.uniform(50, 3000)
        elif category == 'Shopping':
            amount = random.uniform(500, 10000)
        elif category == 'Bills':
            amount = random.uniform(500, 5000)
        elif category == 'Entertainment':
            amount = random.uniform(200, 4000)
        elif category == 'Healthcare':
            amount = random.uniform(100, 5000)
        else:
            amount = random.uniform(50, 2000)
            
        # Add some outliers for anomaly detection
        if random.random() < 0.01: # 1% chance of anomaly
            amount *= random.uniform(5, 10)
            
        data.append({
            'date': txn_date.strftime('%Y-%m-%d'),
            'description': description,
            'category': category,
            'amount': round(amount, 2),
            'payment_method': random.choice(payment_methods),
            'is_income': False
        })
    
    df = pd.DataFrame(data)
    df = df.sort_values(by='date')
    
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    df.to_csv(output_path, index=False)
    print(f"Generated {len(df)} records in {output_path}")

if __name__ == "__main__":
    generate_synthetic_data()
