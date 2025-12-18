# Hardcoded engineer roster
ENGINEERS = {
    'Network': 'Alice (Network)',
    'Hardware': 'Bob (Hardware)', 
    'Software': 'Charlie (Software)',
    'Access': 'Charlie (Software)'
}

def auto_categorize(text):
    """Keyword-based categorization."""
    text_lower = text.lower()
    
    network_keywords = ['network', 'wifi', 'internet', 'connection', 'router', 'lan']
    hardware_keywords = ['hardware', 'computer', 'laptop', 'monitor', 'keyboard', 'printer', 'mouse', 'screen']
    access_keywords = ['login', 'password', 'access', 'account', 'permission']
    
    if any(keyword in text_lower for keyword in network_keywords):
        return 'Network'
    elif any(keyword in text_lower for keyword in hardware_keywords):
        return 'Hardware'
    elif any(keyword in text_lower for keyword in access_keywords):
        return 'Access'
    else:
        return 'Software'

def smart_assign(category):
    """Assign engineer based on category."""
    return ENGINEERS.get(category, ENGINEERS['Software'])

def estimate_effort(priority):
    """SPM effort estimation."""
    effort_map = {
        'Low': '4 Hours',
        'Medium': '12 Hours',
        'High': '24 Hours',
        'Critical': '48 Hours'
    }
    return effort_map.get(priority, '24 Hours')
