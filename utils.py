import re   
from datetime import datetime   

def validate_email(email):
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'   
    return re.match(pattern, email) is not None   

def format_date(date=None):
    if date is None:
        date = datetime.now()   
    return date.strftime('%Y-%m-%d %H:%M:%S')   

def sanitize_input(text):
    if not text:
        return ''   
    text = text.strip()   
    text = re.sub(r'<[^>]+>', '', text)   
    return text   

def generate_id():
    import uuid   
    return str(uuid.uuid4())   

def parse_int(value, default=0):
    try:
        return int(value)   
    except (ValueError, TypeError):
        return default   
