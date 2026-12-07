customer_name = ' alex reed '
customer_email = ' alex.reed@EXAMPLE.COM '

name_clean = customer_name.strip().title()
email_clean = customer_email.strip().lower()

first_name, last_name = name_clean.split()
initials_position = first_name[0] + last_name[0] # J is at position 1, B is at position 6

at_position = email_clean.find('@')
# @ is as position 13
user_name = email_clean[:at_position] # everything before the @ symbol
has_at_symbol = '@' in email_clean


print(f'Customer: {name_clean}') 
print(f'Email: {email_clean}')
print(f'Username: {user_name}')
print(f'Initials: {initials_position}')
print(f'Has @ symbol: {has_at_symbol}')