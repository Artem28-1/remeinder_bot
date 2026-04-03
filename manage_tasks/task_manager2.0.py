import json
import check_date 



def main():
    tasks = Tasks()
    while True:    
        # os.system('cls' if os.name == 'nt' else 'clear')
        
        print_menu()

        given_task = input("Input a number 1 to 6: ").strip()

        match given_task:
            case "1":
                print("Alredy existing tasks:") 
                tasks.display_tasks()
                create_task(tasks)        
            case "2":
                tasks.display_tasks()
                rename_task(tasks)

            case "3":
                tasks.display_tasks()
                delete_task(tasks)
            case "4":
                tasks.display_tasks()
            case "5":
                tasks.display_tasks()
                change_content(tasks)
            case "6":
                break

def print_menu():
    list_of_tasks = [
        "Create new task",
        "Rename task",
        "Delete task",
        "Display all tasks",
        "Change content",   
        "Stop the program",
    ]
    
    for i in range(len(list_of_tasks)):
        print(f"{i+1}. {list_of_tasks[i]}")


def delete_task(tasks):
    while True:
        task_to_delete = get_input("Task to delete: ")
        
        if task_to_delete:
            try:
                tasks.delete_task(task_to_delete)
                break
            except KeyError:
                if input("Would you like to cencel the task deletion?(yes/no)").strip().casefold() == "yes":
                    return()
        else:
            break

def get_deadline():
    while True: 
        deadline = get_input("What is the date untill the task should be done?(in dd.mm.yyyy format) ")
        if deadline:
            if check_date.check_date(deadline):
                return(deadline)
            else:
                if input("Would you like to try again(yes/no)").strip().casefold().capitalize() == "yes":
                    pass
                else:
                    return None
        else:
            return None
            



def get_input(prompt):
    while True:

        user_input = input(prompt).strip().casefold().capitalize()
        if not user_input:
            answer = input('You have not entered anything.' \
            ' Would you like to cencel?(yes/no): ').strip().casefold()
            if answer == "yes":
                print("Successfuly cenceled")
                return(None)
            else:
                user_input = input(prompt).strip().casefold().capitalize()
        else:
            return(user_input)



def create_task(tasks):
    proceed = True
    
    name = get_input("Name of the task you would like to create: ")
    if not name:
        print("Task creation is cenceled")
        proceed = False

    while proceed:
        content = get_input("What shall be the content of the task you are creating? : ")
        if not content:
            proceed = False
        else:
            break
    while proceed:
        deadline = get_deadline()
        if not content:
            proceed = False
        else:
            tasks.create_task(name, content, deadline)
            break

    


def change_content(tasks):
    new_content = False
    
    
    while True:
        task_name = get_input("Content of which file you would like to change ? ")
        if task_name:
            new_content = get_input("What shall be new content of the task? ")
            
        if task_name and new_content:
            try:
                tasks.change_content(task_name, new_content)
                break
            except KeyError:
                print("Unable to find the task")
                answer = input("Would you like to try again(yes/no)?").strip().casefold().capitalize()
                if answer == "Yes":
                    pass
                else:
                    break
        else:
            break



def rename_task(tasks):
    previous_name = get_input("Name of the task you would like to rename: ")
    if not previous_name:  
        print("Task renaming is cancelled.")
    else:
        while True: 
            new_name = get_input("What is the new name of the task you want to rename? : ")
            if not new_name:
                break
            else:
                try:
                    tasks.rename_task(previous_name, new_name)
                    print(f"Task '{previous_name}' successfully renamed to '{new_name}'.")  
                    break
                except KeyError:
                    print("Task with this name was not found.") 
                    if input("Would you like to try again? (yes/no): ").strip().casefold() == "no":
                        print("Successfully cancelled.")
                        break
                

class Tasks:
    file_with_tasks = "tasks.json"
    
    def __init__(self):
        try:
            with open(self.file_with_tasks, "r") as f:
                data = json.load(f)
                information = data["information"]
                tasks = data["tasks"]
                if not isinstance(data, dict): 
                    tasks = []
                    information = {"longest_name" : 5,
                                 "longest_content": 5,
                                 "amount_of_tasks": 0}
        except (FileNotFoundError, json.JSONDecodeError, KeyError):
            tasks = []
            information = {"longest_name" : 5,
                            "longest_content": 5,
                            "amount_of_tasks": 0}

        self.data = {"information": information,
                    "tasks": tasks,}

    
    def create_task(self, name, content, deadline, are_new_tasks = True):
        task_dict = {"name" : name,
                     "content": content,
                     "deadline" : deadline}
        
        self.data["tasks"].append(task_dict)
        if are_new_tasks:
            self.data["information"]["amount_of_tasks"] += 1
        self.update_data()
        self.save()
    
    def delete_task(self, task_to_delete):
        if len(self.data["tasks"][task_to_delete]) == self.data['information']['longest_content']:
            self.data['information']['longest_content'] = 0
        
        if len(task_to_delete) == self.data['information']['longest_name']:
            self.data['information']['longest_name'] = 0
        
        del self.data['tasks'][task_to_delete]
        
        self.data["information"]["amount_of_tasks"] -= 1
        self.update_data()
        self.save()
  
    
    def rename_task (self, previous_name, new_name):
        content = self.data["tasks"].pop(previous_name)
        self.create_task(new_name, content, are_more_tasks = False)
        self.update_data()  
         

    def change_content(self, name, new_content):
        self.data["tasks"][name] = new_content
        self.update_data()
        self.save()


    def update_data(self):
        for task in self.data["tasks"]:
            length = len(task["name"])
            
            if length> self.data["information"]["longest_name"]:
                self.data["information"]["longest_name"] = length
            
            length = len(task["content"])

            if length > self.data["information"]["longest_content"]:
                self.data["information"]["longest_content"] = length
    
    
    def display_tasks(self):
        name_length = int(self.data['information']['longest_name'])
        content_length = int((self.data['information']['longest_content']))
        print("-" * (name_length + content_length + 5))


        n = 0
        for task in self.data["tasks"]:
            n += 1
            
            name = task["name"]
            content = task["content"]
            deadline = task["deadline"]

            print(f"{n}. {name} | {content} till {deadline}")
        
        print("-" * (name_length + content_length + 5))

     
     
     
        # for name in self.data["tasks"]:
        #     print(f"{name:<{name_length}}  | {content:>{content_length}}")

    
    
    def save(self):        
        with open(self.file_with_tasks, "w") as f:
            json.dump(self.data, f)
            print("File successfuly saved.")


if __name__ == "__main__":
    main()
# print(get_deadline())
