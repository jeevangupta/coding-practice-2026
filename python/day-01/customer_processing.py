customers = [
    {"id": 1, "name": "John", "email": "JOHN@GMAIL.COM", "country": "USA"},
    {"id": 2, "name": "Alice", "email": "alice@yahoo.com", "country": "India"},
    {"id": 3, "name": "Bob", "email": "BOB@GMAIL.COM", "country": "USA"},
    {"id": 4, "name": "David", "email": "", "country": "UK"},
    {"id": 5, "name": "Emma", "email": "emma@gmail.com", "country": "India"},
    {"id": 6, "name": "Mike", "email": "mike@yahoo.com", "country": "UK"},
]

'''
Your tasks:
1. Print all customer names.
2. Find customers from India.
3. Find customers with missing email addresses.
4. Normalize all email addresses to lowercase and remove surrounding whitespace.
5. Count the number of customers per country.
6. Find all customers whose email domain is gmail.com.
'''

def print_customer_names(customers):
    print("Customer Names:")
    for customer in customers:
        print(customer["name"])

def find_customers_from_india(customers):
    print("\nCustomers from India:")
    for customer in customers:
        if customer["country"].lower() == "india":
            print(customer["name"])

def find_customers_with_missing_email(customers):
    print("\nCustomers with Missing Email Addresses:")
    for customer in customers:
        if not customer["email"].strip():
            print(customer["name"])

def normalize_email_addresses(customers):
    for customer in customers:
        customer["email"] = customer["email"].strip().lower()

def count_customers_per_country(customers):
    country_count = {}
    for customer in customers:
        country = customer["country"]
        if country in country_count:
            country_count[country] += 1
        else:
            country_count[country] = 1
    print("\nNumber of Customers per Country:")
    for country, count in country_count.items():
        print(f"{country}: {count}")

def find_customers_with_gmail_domain(customers):
    print("\nCustomers with Gmail Domain:")
    for customer in customers:
        if customer["email"].endswith("@gmail.com"):
            print(customer["name"])


                    
if __name__ == "__main__":
    print_customer_names(customers)
    find_customers_from_india(customers)
    find_customers_with_missing_email(customers)
    normalize_email_addresses(customers)
    count_customers_per_country(customers)
    find_customers_with_gmail_domain(customers)

