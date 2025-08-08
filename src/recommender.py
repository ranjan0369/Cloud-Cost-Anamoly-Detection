import logging

def recommend_actions(row):
    '''
    Simple heuristics-based recommendations based on Service and Cost spike.
    row is a pandas Series with at least 'Service' and 'Cost' keys.
    '''
    svc = str(row.get('Service','Total')).lower()
    cost = float(row.get('Cost', 0.0))
    suggestions = []
    if 'ec2' in svc:
        suggestions.append('Check idle EC2 instances and autoscaling groups; consider stopping or rightsizing.')
    if 's3' in svc:
        suggestions.append('Review recent large uploads; consider lifecycle policies or Glacier for archival.')
    if 'rds' in svc:
        suggestions.append('Check for snapshot churn or unexpected read replicas.')
    if not suggestions:
        suggestions.append('Investigate unusual activity across services; check deployment logs and recent config changes.')
    logging.info(f"Recommendation for {svc}: {suggestions[0]}")
    return suggestions