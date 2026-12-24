'''
Remove duplicate emails
Use the same customer data.

Requirements:
- Compare emails without case sensitivity.
- Ignore empty email addresses.
- Keep the first occurrence of each email.
- Return a new list without modifying the original list.

'''
from customer_processing import customers


def remove_duplicate_emails(customers):
    seen_emails = set()
    unique_customers = []
    for customer in customers:
        email = customer["email"].strip().lower()
        if email and email not in seen_emails:
            seen_emails.add(email)
            unique_customers.append(customer)
    return unique_customers


if __name__ == "__main__":
    unique_customers = remove_duplicate_emails(customers)
    print("Unique Customers:")
    for customer in unique_customers:
        print(customer["name"], "-", customer["email"])