import os
import csv

os.makedirs('data/raw', exist_ok=True)
# crear sales_data.csv de ejemplo
with open('data/raw/sales_data.csv', 'w', newline='', encoding='utf-8') as f:
    writer = csv.DictWriter(f, fieldnames=['id','product','quantity','price','region'])
    writer.writeheader()
    writer.writerow({'id':'1','product':'A','quantity':'2','price':'10','region':'north'})
# crear product_catalog.csv
with open('data/raw/product_catalog.csv', 'w', newline='', encoding='utf-8') as f:
    writer = csv.DictWriter(f, fieldnames=['product','category'])
    writer.writeheader()
    writer.writerow({'product':'A','category':'cat1'})
print("Sample data created")
