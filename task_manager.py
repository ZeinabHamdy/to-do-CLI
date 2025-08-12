import json
import os
from task import Task  


class TaskManager():

    def __init__(self, file_path='tasks.json'):
        self.file_path = file_path 
        self.tasks=[]
        self.load_tasks()
        self.next_id=self.get_next_id()

    def get_next_id(self):
        if self.tasks == []:
            return 1
        return max(int(task.id) for task in self.tasks) + 1

    def load_tasks(self):
        self.tasks.clear()
        if not os.path.exists(self.file_path) or os.path.getsize(self.file_path) == 0:
            self.tasks = []
            return
        with open(self.file_path, "r") as file:
            tasks_data = json.load(file)
            for task in tasks_data:
                self.tasks.append(Task(task["name"], task["description"], task["priority"], task["status"], task["category"], int(task['id']), task['created_at']))

    def save_tasks(self):
        to_save = []
        for task in self.tasks:
            to_save.append({
                "id": int(task.id),
                "name": task.name,
                "description": task.description,
                "priority": task.priority,
                "status": task.status,
                "category": task.category,
                "created_at": task.created_at
            })
        with open(self.file_path, "w", encoding="utf-8") as f: 
            json.dump(to_save, f, ensure_ascii=False, indent=4)

    def add_task(self, task: Task):
        task.id = self.next_id
        self.tasks.append(task)
        self.save_tasks()
        self.load_tasks()
        print('task added successfully.')
    
    def delete_task(self, id: int):
        for task in self.tasks:
            if int(task.id) == id:
                self.tasks.remove(task)
                self.save_tasks() 
                print('task deleted successfully.')
                return
        raise ValueError("This task is not found")

    def list_tasks(self, curr = None, is_tasks=True):
        if is_tasks:
            curr = self.tasks
        for task in curr:
            print(task)

    def mark_done(self, id: int):
        for task in self.tasks:
            if int(task.id) == id:
                task.status='done'
                print('task marked done successfully.')
                self.save_tasks() 
                return
        raise ValueError("This task is not found")

    def update_task(self, id: int, **kwargs):
        for task in self.tasks:
            if int(task.id) == id:
                for key, value in kwargs.items():
                    if hasattr(task, key):
                        setattr(task, key, value)
                self.save_tasks()
                print('task updated successfully')
                return
        raise ValueError("This task is not found")

    def search_by_category(self, value: str):  
        out  = []
        for task in self.tasks:
            if task.category.lower() == value.lower() :
                out.append(task)
        if out == [] :
            print('no category matches the given value')
            return
        return self.list_tasks(out, False)
    
    def search_by_name(self, value: str):
        out =[] 
        for task in self.tasks:
            if task.name.lower() == value.lower() :
                out.append(task)
        if out == [] :
            print('no task name matches the given value')
            return
        return self.list_tasks(out, False)
    
    def search_by_priority(self, value: str):
        if value not in Task.allowed_priorities:
            raise ValueError(f"Priority must be one of {Task.allowed_priorities}")
        out =[] 
        for task in self.tasks:
            if task.priority.lower() == value.lower() :
                out.append(task)
        if out == [] :
            print('no task priority matches the given value')
            return
        return self.list_tasks(out, False)


