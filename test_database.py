from app.database.db import create_database, get_payment_details

create_database()

result = get_payment_details("STU002")

print(result)