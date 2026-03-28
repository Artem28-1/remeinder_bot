import json
import sys

def main():
    ...

def delete_task():
    task = input("What task would you like to delete? ")
    
    try:
        file = get_file(task)
    except:
        print("This file doesn't exist")
    else:
        try:
            with open(task, 'w') as f:
                json.dump(file, f)
        except FileNotFoundError:
            sys.exit("No such file")
        except json.JSONDecodeError:
            sys.exit("No tasks yet")

def get_file(task):
    try :
        with open(task, 'r') as f:
            data = json.load(f)
            print(data)
    except FileNotFoundError:
        print("No such file")
    except json.JSONDecodeError:
        print("No tasks yet")


def edit_status(task_dict): 
    try:
        delete_task()
    except:
        print("This task is non existant")


def create_task():
    while True:
        content = input('Enter content of the task you would like to create: ')
        if not content:
            print('You have not entered anything as content.' \
            ' Would you like to cence creation of the task?(type No for no): ')
        else:
            content = content
            name = input('Enter the name of the task you would like to create: ').casefold().capitalize()
            break
    task_dict = {'name' : name,
                'status' : False,
                'content' : content,
    }
    with open('tasks.json', 'w') as f:
                json.dump(task_dict, f)


if __name__ == '__main__':
    # create_task()
    delete_task()