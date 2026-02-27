
import csv
import json
import pickle

print("="*70)
print(" CREATING TEST FILES")
print("="*70)

data = [
    ['door', '3', '7', '0'],
    ['sand', '12', '5', '1'],
    ['brush', '22', '34', '5'],
    ['poster', 'red', '8', 'stick']
]

print("\n[1/3] Creating test.csv...")
with open('test.csv', 'w', newline='') as f:
    writer = csv.writer(f)
    writer.writerows(data)
print("Created test.csv")

print("\n[2/3] Creating test.json...")
with open('test.json', 'w') as f:
    json.dump(data, f, indent=2)
print("Created test.json")

print("\n[3/3] Creating test.pickle...")
with open('test.pickle', 'wb') as f:
    pickle.dump(data, f)
print("Created test.pickle")

print("\n" + "="*70)
print(" SUCCESS! All test files created!")
print("="*70)

print("\n Files in your project:")
import os
for filename in os.listdir('.'):
    if filename.endswith(('.csv', '.json', '.pickle')):
        size = os.path.getsize(filename)
        print(f"{filename} ({size} bytes)")

print("\n Ready to test! Try these commands:")
print("-"*70)
print("python reader.py test.csv output.csv 0,0,piano 1,1,mug")
print("python reader.py test.csv output.json 0,0,hello")
print("python reader.py test.json output.pickle 2,2,world")
print("-"*70)