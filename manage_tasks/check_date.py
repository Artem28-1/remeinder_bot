from datetime import datetime



def check_date(date_str, format=("%Y-%m-%d")):
    try:
        task_date = datetime.strptime(date_str, format)
    except ValueError:
        print("Invalid date")
        return(False)
        
    today = datetime.today().replace(hour=0, minute=0, second=0, microsecond=0)

    if date_str > today:
        print("The date is upcomming")
        return(True)
    elif date_str == today:
        print("The date is today")
        return(True)
    else:
        print("The date is in the passt")
        return(False)

    