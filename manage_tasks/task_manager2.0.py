import json
# import os




file_with_tasks = "tasks.json"
def main():

    
    tasks = Tasks()
    while True:    
        # os.system('cls' if os.name == 'nt' else 'clear')
        
        print_menu()

        given_task = input("Input a number 1 to 5: ").strip()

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
                break

def print_menu():
    list_of_tasks = [
        "Create new task",
        "Rename task",
        "Delete task",
        "Display all tasks",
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
            break
        else:
            tasks.create_task(name, content)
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
                self.information = data["information"]
                self.tasks = data["tasks"]
                if not isinstance(data, dict): 
                    self.tasks = {}
                    self.information = {"longest_name" : 5,
                                 "longest_content": 5,
                                 "amount_of_tasks": 0}
        except (FileNotFoundError, json.JSONDecodeError, KeyError):
            self.tasks = {}
            self.information = {"longest_name" : 5,
                            "longest_content": 5,
                            "amount_of_tasks": 0}

        self.data = {"information": self.information,
                    "tasks": self.tasks,}

    
    def create_task(self, name, content):
        self.tasks[name] = content
        self.information["amount_of_tasks"] += 1
        self.update_data()
        
        self.save()
    
    def delete_task(self, task_to_delete):
   
        if len(self.data["tasks"]) == self.data['information']['longest_content']:
            self.data['information']['longest_content'] = 0
        
        if len(task_to_delete) == self.data['information']['longest_name']:
            self.data['information']['longest_name'] = 0
        
        del self.data['tasks'][task_to_delete]
        
        self.information["amount_of_tasks"] -= 1
        self.update_data()
        self.save()
  
    
    def rename_task (self, previous_name, new_name):
        content = self.tasks.pop(previous_name)
        self.create_task(new_name, content)
        self.update_data()   


    def update_data(self):
        for name, content in self.tasks.items():
            length = len(name)
            
            if length> self.information["longest_name"]:
                self.data["information"]["longest_name"] = length
            
            length = len(content)

            if length > self.information["longest_content"]:
                self.data["information"]["longest_content"] = length
    
    
    def display_tasks(self):
        name_length = int(self.data['information']['longest_name'])
        content_length = int((self.data['information']['longest_content']))
        print("-" * (name_length + content_length + 5))

        
        for name, content in self.tasks.items():
            print(f"{name:<{name_length}}| {content:>{content_length}}")
        print("-" * (name_length + content_length + 5))
    
    
    def save(self):        
        with open(self.file_with_tasks, "w") as f:
            json.dump(self.data, f)
            print("File successfuly saved.")


if __name__ == "__main__":
    main()
