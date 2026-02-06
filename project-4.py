def input_data():
    rows = int(input("Enter number of rows: "))
    cols = int(input("Enter number of columns: "))

    data = []
    for i in range(rows):
        row = []
        print(f"Enter elements for row {i + 1}:")
        for j in range(cols):
            row.append(int(input()))
        data.append(row)
    return data


def display_summary(data):
    flat_data = [item for row in data for item in row]

    print("Data Summary:")
    print("Total elements:", len(flat_data))
    print("Maximum:", max(flat_data))
    print("Minimum:", min(flat_data))
    print("Sum:", sum(flat_data))
    print("Average:", sum(flat_data) / len(flat_data))


def factorial(n):
    if n == 0 or n == 1:
        return 1
    return n * factorial(n - 1)


def filter_data(data, threshold):
    flat_data = [item for row in data for item in row]
    filtered = list(filter(lambda x: x > threshold, flat_data))
    return filtered


def sort_data(data):
    flat_data = [item for row in data for item in row]
    flat_data.sort()
    return flat_data


def dataset_statistics(data):
    flat_data = [item for row in data for item in row]
    return max(flat_data), min(flat_data), sum(flat_data)

dataset = []

while True:
    print("\nWelcome to the Data Analyzer and Transformer ")
    print("Main Menu:")
    print("1. Input Data")
    print("2. Display Data Summary ")
    print("3. Calculate Factorial ")
    print("4. Filter Data by Threshold ")
    print("5. Sort Data")
    print("6. Display Dataset Statistics ")
    print("7. Exit Program")

    choice = int(input("Please enter your choice: "))

    if choice == 1:
        dataset = input_data()

    elif choice == 2:
        if dataset:
            display_summary(dataset)
        else:
            print("No data available!")

    elif choice == 3:
        num = int(input("Enter a number: "))
        print("Factorial:", factorial(num))

    elif choice == 4:
        if dataset:
            t = int(input("Enter threshold value: "))
            print("Filtered Data:", filter_data(dataset, t))
        else:
            print("No data available!")

    elif choice == 5:
        if dataset:
            print("Sorted Data:", sort_data(dataset))
        else:
            print("No data available!")

    elif choice == 6:
        if dataset:
            mx, mn, total = dataset_statistics(dataset)
            print("Maximum:", mx)
            print("Minimum:", mn)
            print("Sum:", total)
        else:
            print("No data available!")

    elif choice == 7:
        print("Exiting Program...")
        break

    else:
        print("Invalid choice! Try again.")
