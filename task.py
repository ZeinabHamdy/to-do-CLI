from datetime import datetime


class Task:
    _id_counter = 1  # auto-increment task id
    allowed_priorities = ['low', 'medium', 'high']
    allowed_statuses = ['pending', 'done']

    def __init__(self, name: str, description: str, priority: str, status: str):
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Name must be a non-empty string.")

        if priority not in Task.allowed_priorities:
            raise ValueError(f"Priority must be one of {Task.allowed_priorities}")

        if status not in Task.allowed_statuses:
            raise ValueError(f"Status must be one of {Task.allowed_statuses}")

        self.id = Task._id_counter
        Task._id_counter += 1  
        self.created_at = datetime.now()
        self.name = name
        self.description = description
        self.priority = priority
        self.status = status

    def __str__(self):
        return f'Task {self.id}: {self.name} (Status: {self.status}, Priority: {self.priority})'

