raw_ticket = ' joc-104 | mORgAn cArTeR | gutter_cleaning '
ticket_code, customer_name, service = raw_ticket.split('|')
ticket_code = ticket_code.strip().upper()
customer_name = customer_name.strip().title()
first_name, last_name = customer_name.split()
initials_position = first_name[0] + last_name[0]
service = service.replace('_', ' ').strip().title()
has_tc = ticket_code.startswith('JOC-')



print(f'Ticket Code: {ticket_code}')
print(f'Customer: {customer_name}')
print(f'Intials: {initials_position}')
print(f'Service: {service}')
print(f'Junebug ticket: {has_tc}')

#just getting more practice with string methods and formatting throughout python.
#I want to make sure I understand how to manipulate strings and format output correctly. This code takes a raw ticket string, processes it to extract relevant information, and formats it for display.