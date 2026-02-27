import sys
import csv
import json
import pickle
import os


class FileHandler:

    def __init__(self, filepath):
        self.filepath = filepath
        self.data = []

    def parse_change(self, change_string):
        try:
            parts = change_string.split(',', 2)

            if len(parts) != 3:
                print(f"Warning: Invalid change format '{change_string}'")
                return None, None, None

            col = int(parts[0])
            row = int(parts[1])
            value = parts[2]

            return col, row, value

        except ValueError:
            print(f"Warning: Invalid numbers in '{change_string}'")
            return None, None, None

    def apply_changes(self, changes):
        for change in changes:
            col, row, value, error = self.parse_change_with_validation(change)

            if error:
                print(f"Warning: Skipping change '{change}': {error}")
                continue


            if row < 0 or row >= len(self.data):
                print(f"Warning: Row {row} doesn't exist (max: {len(self.data) - 1})")
                continue


            if col < 0 or col >= len(self.data[row]):
                print(f"Warning: Column {col} doesn't exist in row {row} (max: {len(self.data[row]) - 1})")
                continue


            self.data[row][col] = value
            print(f"Applied change: Set cell ({col}, {row}) to '{value}'")

    def parse_change_with_validation(self, change_string):
        parts = change_string.split(',', 2)

        if len(parts) != 3:
            return None, None, None, "Invalid format. Expected 'X,Y,value'"

        if not parts[0].lstrip('-').isdigit() or not parts[1].lstrip('-').isdigit():
            return None, None, None, "Column and row must be integers"

        col = int(parts[0])
        row = int(parts[1])
        value = parts[2]

        return col, row, value, None

    def display(self):
        print("\nFile contents:")
        print("-" * 50)
        for row in self.data:
            print(','.join(str(cell) for cell in row))
        print("-" * 50)

    def read(self):
        raise NotImplementedError("Subclass must implement read()")

    def write(self, destination):
        raise NotImplementedError("Subclass must implement write()")


class CSVHandler(FileHandler):

    def read(self):
        with open(self.filepath, 'r', newline='', encoding='utf-8') as file:
            reader = csv.reader(file)
            self.data = [row for row in reader]
        print(f"Loaded {len(self.data)} rows from CSV")

    def write(self, destination):
        with open(destination, 'w', newline='', encoding='utf-8') as file:
            writer = csv.writer(file)
            writer.writerows(self.data)
        print(f"Successfully saved to CSV: '{destination}'")


class JSONHandler(FileHandler):

    def read(self):
        with open(self.filepath, 'r', encoding='utf-8') as file:
            self.data = json.load(file)

        self.data = [[str(cell) for cell in row] for row in self.data]
        print(f"Loaded {len(self.data)} rows from JSON")

    def write(self, destination):
        with open(destination, 'w', encoding='utf-8') as file:
            json.dump(self.data, file, indent=2)
        print(f"Successfully saved to JSON: '{destination}'")


class PickleHandler(FileHandler):

    def read(self):
        with open(self.filepath, 'rb') as file:  # 'rb' = read binary
            self.data = pickle.load(file)

        self.data = [[str(cell) for cell in row] for row in self.data]
        print(f"Loaded {len(self.data)} rows from Pickle")

    def write(self, destination):
        with open(destination, 'wb') as file:  # 'wb' = write binary
            pickle.dump(self.data, file)
        print(f"Successfully saved to Pickle: '{destination}'")


def get_file_extension(filepath):

    return os.path.splitext(filepath)[1].lower()


def create_handler(filepath):

    extension = get_file_extension(filepath)

    if extension == '.csv':
        return CSVHandler(filepath)
    elif extension == '.json':
        return JSONHandler(filepath)
    elif extension == '.pickle':
        return PickleHandler(filepath)
    else:
        print(f"Error: Unsupported file type '{extension}'")
        print("Supported types: .csv, .json, .pickle")
        sys.exit(1)


def list_directory_files(directory_path):

    if os.path.exists(directory_path):
        print(f"\nFiles in directory '{directory_path}':")
        for item in os.listdir(directory_path):
            full_path = os.path.join(directory_path, item)
            if os.path.isfile(full_path):
                print(f"  - {item}")
    else:
        print(f"Directory '{directory_path}' does not exist")


def main():

    if len(sys.argv) < 3:
        print("Usage: python reader.py <src> <dst> <change1> <change2> ...")
        print("\nExamples:")
        print("  python reader.py data.csv output.json 0,0,piano 1,1,mug")
        print("  python reader.py input.json output.pickle 0,0,hello")
        print("  python reader.py file.pickle result.csv 2,2,test")
        sys.exit(1)

    src_path = sys.argv[1]
    dst_path = sys.argv[2]
    changes = sys.argv[3:]

    if not os.path.exists(src_path):
        print(f"Error: Source file '{src_path}' does not exist")

        dir_path = os.path.dirname(src_path) or '.'
        list_directory_files(dir_path)
        sys.exit(1)

    if not os.path.isfile(src_path):
        print(f"Error: '{src_path}' is not a file")
        sys.exit(1)

    print(f"Reading from '{src_path}'...")
    handler = create_handler(src_path)

    handler.read()

    if changes:
        print(f"\nApplying {len(changes)} change(s)...")
        handler.apply_changes(changes)
    else:
        print("\nNo changes to apply")

    handler.display()

    dst_extension = get_file_extension(dst_path)

    if dst_extension == '.csv':
        dst_handler = CSVHandler(dst_path)
        dst_handler.data = handler.data
        dst_handler.write(dst_path)
    elif dst_extension == '.json':
        dst_handler = JSONHandler(dst_path)
        dst_handler.data = handler.data
        dst_handler.write(dst_path)
    elif dst_extension == '.pickle':
        dst_handler = PickleHandler(dst_path)
        dst_handler.data = handler.data
        dst_handler.write(dst_path)
    else:
        print(f"Error: Unsupported destination file type '{dst_extension}'")
        sys.exit(1)


if __name__ == "__main__":
    main()