from task import Task
from task_manager import TaskManager


def menu():
    print("\n==== Todo CLI ====")
    print("1. Add task")
    print("2. List tasks")
    print("3. Delete task")
    print("4. Mark task as done")
    print("5. Update task")
    print("6. Search by category")
    print("7. Search by name")
    print("8. Search by priority")
    print("0. Exit")

def input_task():
    name = input("Enter task name: ")
    description = input("Enter description: ")
    priority = input("Enter priority (low, medium, high): ")
    status = input("Enter status (pending, done): ")
    category = input("Enter category: ")
    return Task(name, description, priority, status, category)


def main():
    manager = TaskManager('tasks.json')


    while True:
        menu()
        input_choice = input('Chose an option ... ')

        if input_choice == '1':
            manager.add_task(input_task())
        
        elif input_choice == '2':
            manager.list_tasks()
        
        elif input_choice == '3':
            ID = int(input('Enter the value of ID of task...'))
            manager.delete_task(ID)

        elif input_choice == '4':
            ID = int(input('Enter the value of ID of task...'))
            manager.mark_done(ID)

        elif input_choice == '5':
            ID = int(input('Enter the value of ID of task...'))
            name = input("Enter task name: ")
            description = input("Enter description: ")
            priority = input("Enter priority (low, medium, high): ")
            status = input("Enter status (pending, done): ")
            category = input("Enter category: ")
            manager.update_task(ID, name=name, description=description, priority=priority, status=status, category=category)

        elif input_choice == '6':
            value = input('Enter category name...')
            manager.search_by_category(value)
        
        elif input_choice == '7' :
            value = input('Enter name of task...')
            manager.search_by_name(value)

        elif input_choice == '8':
            value = input('Enter priority needed...')
            manager.search_by_priority(value)
        
        else :
            exit()


main()

