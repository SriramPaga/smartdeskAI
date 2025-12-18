import pandas as pd
from database_service import DatabaseService

def generate_dashboard_data():
    """Generate analytics data for dashboard."""
    db_service = DatabaseService()
    tickets = db_service.fetch_all_tickets()
    
    if not tickets:
        return pd.DataFrame()
    
    df = pd.DataFrame(tickets)
    df['created_at'] = pd.to_datetime(df['created_at'])
    df['priority'] = df['priority'].astype(str)
    df['status'] = df['status'].astype(str)
    
    return df
