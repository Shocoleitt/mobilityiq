
# =====================================================
# MOBILITYIQ - DAY 1: PYTHON REFRESH
# =====================================================


# -----------------------------------------------------
# EXERCISE 1: REMOVE DUPLICATES
# -----------------------------------------------------

customer_ids = [
    101, 102, 103, 101, 104, 105, 102,
    106, 107, 103, 108, 109, 105
]

unique_ids = []

for customer_id in customer_ids:
    if customer_id not in unique_ids:
        unique_ids.append(customer_id)

print("EXERCISE 1: REMOVE DUPLICATES")
print(unique_ids)


# -----------------------------------------------------
# EXERCISE 2: COUNT WORD FREQUENCIES
# -----------------------------------------------------

customer_feedback = [
    "good", "excellent", "good", "average",
    "excellent", "good", "poor", "average",
    "good", "excellent", "poor", "good"
]

word_count = {}

for word in customer_feedback:
    if word not in word_count:
        word_count[word] = 1
    else:
        word_count[word] += 1

print("\nEXERCISE 2: WORD FREQUENCIES")
print(word_count)


# -----------------------------------------------------
# EXERCISE 3: FIND THE SECOND-LARGEST VALUE
# -----------------------------------------------------

transaction_amounts = [
    15000, 45000, 12000, 89000, 34000,
    89000, 56000, 25000, 67000, 45000
]

largest = None
second_largest = None

for amount in transaction_amounts:

    if largest is None or amount > largest:
        second_largest = largest
        largest = amount

    elif amount != largest and (
        second_largest is None or amount > second_largest
    ):
        second_largest = amount

print("\nEXERCISE 3: SECOND-LARGEST VALUE")
print(second_largest)


# -----------------------------------------------------
# EXERCISE 4: GROUP RECORDS BY CATEGORY
# -----------------------------------------------------

sales_records = [
    {"product": "Laptop", "category": "Electronics", "amount": 500000},
    {"product": "Phone", "category": "Electronics", "amount": 300000},
    {"product": "Rice", "category": "Groceries", "amount": 50000},
    {"product": "Beans", "category": "Groceries", "amount": 30000},
    {"product": "Shirt", "category": "Fashion", "amount": 25000},
    {"product": "Shoes", "category": "Fashion", "amount": 45000},
    {"product": "Television", "category": "Electronics", "amount": 250000},
    {"product": "Milk", "category": "Groceries", "amount": 12000},
    {"product": "Dress", "category": "Fashion", "amount": 65000}
]

grouped_sales = {}

for record in sales_records:

    category = record["category"]
    product = record["product"]

    if category not in grouped_sales:
        grouped_sales[category] = [] 

    grouped_sales[category].append(product)

print("\nEXERCISE 4: GROUP RECORDS BY CATEGORY")
print(grouped_sales)


# -----------------------------------------------------
# EXERCISE 5: CALCULATE SUMMARY STATISTICS
# -----------------------------------------------------

daily_sales = [
    15000, 25000, 10000, 40000, 30000,
    55000, 18000, 62000, 35000, 27000,
    48000, 22000, 75000, 31000, 42000
]

total_sales = sum(daily_sales)
average_sales = total_sales / len(daily_sales)
highest_sale = max(daily_sales)
lowest_sale = min(daily_sales)
number_of_transactions = len(daily_sales)

print("\nEXERCISE 5: SUMMARY STATISTICS")
print("Total sales:", total_sales)
print("Average sales:", average_sales)
print("Highest sale:", highest_sale)
print("Lowest sale:", lowest_sale)
print("Number of transactions:", number_of_transactions)
