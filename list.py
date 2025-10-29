todo_list = []

def add_task(tasks: list, task: str) -> None:
    tasks.append(task)




def show_all_tasks(tasks: list) -> None:
    if len(tasks) == 0:
        print("The task list is empty.")
    else:
        print("The list:")
        for i, j in enumerate(tasks):
            print(i+1, j)
    print()
    print()




def get_user_choice() -> str:
    print("1. Add a task")
    print("2. Show me the list")
    print("3. Deleting a task")
    print("4. Edit a task")
    print("5. Search for a task by word")
    print("6. Mark a task as done")
    print("7. exit")

    n = int(input("Please choose what you would like to do:"))
    return n



def delete_task(tasks: list, index: int) -> bool:
   try:
     if index <= len(tasks):
      tasks.pop(index-1)
      return True
   except: 
       return False
   



def edit_task(tasks: list, index: int, new_task: str) -> bool:
   try:
     if index <= len(tasks):
       tasks[index-1] = new_task
       return True
   except:
      return False
   





def search_tasks(tasks: list, keyword: str) -> list:
   my_list = []
   for i, j in enumerate(tasks):
     if keyword in j:
         listi =  [i ,j]
         listi = tuple(listi)
         my_list.append(listi)
   return my_list
   
        
         

   
def mark_task_as_done(tasks: list, index: int) -> bool:
   tasks[index-1] += "✅️"
   print("The task was successfully updated✅️")
   print()
   


         

def main() -> None:
    while True:
        choice = get_user_choice()

        if choice == 1:
            task = input("What would you like to add? ")
            add_task(todo_list, task)

        elif choice == 2:
            show_all_tasks(todo_list)

        elif choice == 3:
            task_num = int(input("Which task would you like to delete? "))
            deleted = delete_task(todo_list, task_num)
            if deleted:
                print("The task was successfully deleted...\n")
            else:
                print("There is no such task number!\n")

        elif choice == 4:
            task_num = int(input("What task would you like to change? "))
            new_task = input("Insert an alternative task: ")
            edited = edit_task(todo_list, task_num, new_task)
            if edited:
                print("The task was successfully replaced...\n")
            else:
                print("There is no such task number!\n")

        elif choice == 5:
            keyword = input("What is the word you want to search for? ")
            results = search_tasks(todo_list, keyword)
            if results:
                print(results, "\n")
            else:
                print("Mission not found!\n")

        elif choice == 6:
            task_num = int(input("What is the task number you would like to update? "))
            if task_num <= len(todo_list):
                mark_task_as_done(todo_list, task_num)
            else:
                print("You have exceeded the mission range!\n")

        elif choice == 7:
            break



    



