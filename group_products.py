import pandas as pd

# Load the Excel file
file_path = 'Book1.xlsx'
df = pd.read_excel(file_path)

# Group by 'product' and count occurrences
product_counts = df.groupby('Product Details').size().reset_index(name='count')

# Print the result
total_count = product_counts['count'].sum()
print(product_counts)
print(f"Total number of products: {total_count}")
