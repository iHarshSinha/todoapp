#!/usr/bin/env python3
"""
Lightweight To-Do list command-line program.

This module implements a minimal, file-backed task list with simple
operations for adding, listing, completing and removing tasks. The
changes made here only adjust documentation and comments; no runtime
behavior is modified.
"""

import json
import os
import sys
from datetime import datetime


class TodoList:
    def __init__(self, filename='todos.json'):
        self.filename = filename
        self.todos = self.load_todos()

    def load_todos(self):
        """Read the persisted task list from the JSON store.

        If the file exists it will be parsed; on parse errors an empty
        list is returned so the application can continue with a clean
        slate.
        """
        if os.path.exists(self.filename):
            try:
                with open(self.filename, 'r') as f:
                    return json.load(f)
            except json.JSONDecodeError:
                return []
        return []

    def save_todos(self):
        """Write the in-memory task list back to disk as JSON."""
        with open(self.filename, 'w') as f:
            json.dump(self.todos, f, indent=2)

    def add_task(self, task):
        """Append a new task entry if `task` contains non-whitespace.

        Returns True on success, False when the provided text is empty
        or only whitespace.
        """
        if not task or task.strip() == '':
            return False
        
        todo_item = {
            'id': len(self.todos) + 1,
            'task': task.strip(),
            'completed': False,
            'created_at': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        }
        self.todos.append(todo_item)
        self.save_todos()
        return True

    def list_tasks(self):
        """Produce a human-readable listing of all tasks.

        When no tasks exist a short, explicit message is returned so
        callers can detect the empty state easily.
        """
        if not self.todos:
            return "No tasks found."
        
        output = []
        output.append("\n" + "="*60)
        output.append("YOUR TO-DO LIST")
        output.append("="*60)
        
        for todo in self.todos:
            status = "✓" if todo['completed'] else "✗"
            output.append(f"{todo['id']}. [{status}] {todo['task']}")
            output.append(f"   Created: {todo['created_at']}")
        
        output.append("="*60 + "\n")
        return "\n".join(output)

    def complete_task(self, task_id):
        """Set a task's completed flag by numeric id.

        Iterates through stored tasks and marks the first matching id
        as completed, then persists the change.
        """
        for todo in self.todos:
            if todo['id'] == task_id:
                todo['completed'] = True
                self.save_todos()
                return True
        return False

    def delete_task(self, task_id):
        """Remove the task matching `task_id` and renumber remaining items.

        Returns True when a task was removed, False otherwise.
        """
        initial_length = len(self.todos)
        # Filter out the target id; keep others
        self.todos = [todo for todo in self.todos if todo['id'] != task_id]

        if len(self.todos) < initial_length:
            # Ensure ids remain sequential after removal
            for i, todo in enumerate(self.todos):
                todo['id'] = i + 1
            self.save_todos()
            return True
        return False

    def clear_all(self):
        """Remove every task from the list and persist the empty state."""
        self.todos = []
        self.save_todos()
        return True


def print_menu():
    """Render the selection menu presented to the user."""
    print("\n" + "="*60)
    print("TO-DO LIST CLI APPLICATION")
    print("="*60)
    print("1. Add Task")
    print("2. View All Tasks")
    print("3. Complete Task")
    print("4. Delete Task")
    print("5. Clear All Tasks")
    print("6. Exit")
    print("="*60)


def main():
    """Interactive entry point for the CLI application."""
    todo_list = TodoList()

    while True:
        print_menu()
        choice = input("\nEnter your choice (1-6): ").strip()

        if choice == '1':
            task = input("Enter task description: ").strip()
            if todo_list.add_task(task):
                print("✓ Task added successfully!")
            else:
                print("✗ Failed to add task. Task cannot be empty.")

        elif choice == '2':
            print(todo_list.list_tasks())

        elif choice == '3':
            try:
                task_id = int(input("Enter task ID to complete: "))
                if todo_list.complete_task(task_id):
                    print(f"✓ Task {task_id} marked as completed!")
                else:
                    print(f"✗ Task {task_id} not found.")
            except ValueError:
                print("✗ Invalid input. Please enter a number.")

        elif choice == '4':
            try:
                task_id = int(input("Enter task ID to delete: "))
                if todo_list.delete_task(task_id):
                    print(f"✓ Task {task_id} deleted successfully!")
                else:
                    print(f"✗ Task {task_id} not found.")
            except ValueError:
                print("✗ Invalid input. Please enter a number.")

        elif choice == '5':
            confirm = input("Are you sure you want to clear all tasks? (yes/no): ").lower()
            if confirm == 'yes':
                todo_list.clear_all()
                print("✓ All tasks cleared!")
            else:
                print("Operation cancelled.")

        elif choice == '6':
            print("\nThank you for using To-Do List CLI!")
            sys.exit(0)

        else:
            print("✗ Invalid choice. Please select 1-6.")


if __name__ == "__main__":
    main()
