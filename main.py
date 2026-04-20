import csv

def csv_parser(file_path):
    with open(file_path, 'r') as file:
        reader = csv.reader(file)
        data = list(reader)
    return data

def main():
    file_path = 'example.csv'  # CSV faylni o'zgartiring
    data = csv_parser(file_path)
    for row in data:
        print(row)

if __name__ == '__main__':
    main()
```

```python
import pandas as pd

def csv_parser(file_path):
    data = pd.read_csv(file_path)
    return data

def main():
    file_path = 'example.csv'  # CSV faylni o'zgartiring
    data = csv_parser(file_path)
    print(data)

if __name__ == '__main__':
    main()
