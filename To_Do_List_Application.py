import time

tasks = []

def add_task():
    task_desc = input('Enter a new task: ')
    task = {
        "description": task_desc,
        "created_at": time.time(),
        "expires_in": None
    }
    tasks.append(task)
    print('Task added successfully')

def add_timed_task():
    task_desc = input('Enter the task: ')
    seconds = int(input('Enter time limit in seconds: '))

    task = {
        "description": task_desc,
        "created_at": time.time(),
        "expires_in": seconds
    }
    tasks.append(task)
    print(f'Timed task added. You have {seconds} seconds to complete it.')

def add_double_task():
    task1 = input('Enter the first task: ').strip()
    task2 = input('Enter the second task: ').strip()

    if task1 and task2:
      tasks.append({
          "description": task1,
          "created_at": time.time(),
          "expires_in": None
      })
      tasks.append({
          "description": task2,
          "created_at": time.time(),
          "expires_in": None
      })
      print('Both tasks added successfully')
    else:
        print('Please enter two valid tasks.')

def view_tasks():
    if len(tasks) == 0:
        print('No tasks')
    else:
        print('List of tasks: ')
        for i, task in enumerate(tasks):
            desc = task["description"]
            expired = False
            if task["expires_in"]:
                elapsed = time.time() - task["created_at"]
                if elapsed > task["expires_in"]:
                    expired = True

            status = "[EXPIRED]" if expired else ""
            print(f'{i+1}. {desc} {status}')


def delete_task():
    if len(tasks) == 0:
        print('No tasks to delete.')
    else:
        print('Tasks:')
        for i, task in enumerate(tasks):
            print(f'{i+1}. {task["description"]}')
        choice = int(input('Enter the task number to delete: '))

        if 0 < choice <= len(tasks):
            del tasks[choice-1]
            print('Task deleted successfully.')
        else:
            print('Invalid task number.')

def main():
    while True:
        print('\n===== To-Do-List Application =====')
        print('1. Add task')
        print('2. Add double task')
        print('3. Add timed task')
        print('4. View task')
        print('5. Delete task')
        print('6. Quit')

        try:
            choice = int(input('Enter your choice: '))
        except ValueError:
            print("Please enter a valid number.")
            continue

        if choice == 1:
            add_task()
        elif choice == 2:
            add_double_task()
        elif choice == 3:
            add_timed_task()
        elif choice == 4:
            view_tasks()
        elif choice == 5:
            delete_task()
        elif choice == 6:
            print('Thank you for using the To-Do-List Application')
            break
        else:
            print('Invalid choice. Please try again.')


# ✅ This must be at the root level
if __name__ == '__main__':
    main()