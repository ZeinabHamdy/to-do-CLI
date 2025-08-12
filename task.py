from datetime import datetime


class Task():
    allowed_priorities = ['low', 'medium', 'high']
    allowed_statuses = ['pending', 'done']

    def __init__(self, name: str, description: str, priority: str, status: str, category: str, id=0, created_at=None):

        if not isinstance(name, str) or not name.strip():
            raise ValueError("Name must be a non-empty string.")
        if priority not in Task.allowed_priorities:
            raise ValueError(f"Priority must be one of {Task.allowed_priorities}")
        if status not in Task.allowed_statuses:
            raise ValueError(f"Status must be one of {Task.allowed_statuses}")
        
        self.id = id # not entered by user
        if created_at is None:
            self.created_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        else:
            self.created_at = created_at
        self.name = name
        self.description = description
        self.priority = priority
        self.category = category
        self.status = status

    def __str__(self):
        return f'Task {self.id}: {self.name} (Description: {self.description}, Priority: {self.priority}, Status: {self.status}, Category: {self.category}, Created_at: {self.created_at})'

