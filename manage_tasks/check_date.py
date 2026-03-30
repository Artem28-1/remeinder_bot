from datetime import datetime

def check_date(date_str, format=("%d.%m.%Y")):
    try:
        task_date = datetime.strptime(date_str, format).date()
    except ValueError:
        print("Invalid date")
        return(False)
        
    today = datetime.today().date()


    if task_date > today:
        print("The date is upcomming")
        return(True)
    elif task_date == today:
        print("The date is today")
        return(True)
    else:
        print("The date is in the passt")
        return(False)

