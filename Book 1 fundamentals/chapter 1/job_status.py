raw_job = '  joc-107 | lawn_mowing | COMPLETE '
job_code, service, status = raw_job.split('|')
job_code = job_code.strip().upper()
service = service.replace('_', ' ').strip().title()
status = status.strip().upper()


print(f'Ticket: {job_code}')
print(f'Service: {service}')
print(f'Status: {status}')
if status == 'COMPLETE':
    print('Next Action: Send invoice')
else:
    print('Next Action: Follow up with customer')

#In this code, we are processing a raw job string to extract the job code, service, and status. We then format and display this information, along with a next action based on the job status. This helps in managing job tickets effectively.