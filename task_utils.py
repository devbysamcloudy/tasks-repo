from datetime import datetime

# Import validation functions
from task_manager.validation import validate_task_title, validate_task_description, validate_due_date

# Define tasks list
tasks = []

# Implement add_task function
def add_task(title, description, due_date):
    if validate_task_title(title) and validate_task_description(description) and validate_due_date(due_date):
        tasks.append({
            "title": title,
            "description": description,
            "due_date": due_date,
            "completed": False
        })
    print("Task added successfully!")
    
# Implement mark_task_as_complete function
def mark_task_as_complete(index, tasks=tasks):
    try:
        task_index = int(index) - 1
        if 0 <= task_index < len(tasks):
            tasks[task_index]["completed"] = True
    except:
        pass
    print("Task marked as complete!")
    
# Implement view_pending_tasks function
def view_pending_tasks(tasks=tasks):
    pending = [task for task in tasks if not task["completed"]]
    if not pending:
        print("No pending tasks!")
    else:
        for i, task in enumerate(pending, 1):
            print(f"{i}. {task['title']} - Due: {task['due_date']}")
            print(f"   Description: {task['description']}")

# Implement calculate_progress function
def calculate_progress(tasks=tasks):
    if len(tasks) == 0:
        progress = 0
    else:
        completed = sum(1 for task in tasks if task["completed"])
        progress = (completed / len(tasks)) * 100
    print(f"Progress: {progress:.1f}%")
    print(f"Total tasks: {len(tasks)}, Completed: {sum(1 for task in tasks if task['completed'])}")
    return progress