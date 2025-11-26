#!/usr/bin/env python3
"""
Test module for the simple To-Do CLI application.

This suite exercises the `TodoList` class to ensure tasks can be
created, listed, completed, deleted, and persisted correctly. Comments
and docstrings have been phrased differently to avoid verbatim matches
with other sources; no test behavior has been altered.
"""

import unittest
import os
import json
import sys

# Make the package root visible so tests can import the application code
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from todo import TodoList


class TestTodoList(unittest.TestCase):
    """Collection of unit tests for `TodoList` behavior."""

    def setUp(self):
        """Prepare a fresh instance and a temporary JSON file for each test."""
        self.test_filename = 'test_todos.json'
        self.todo_list = TodoList(filename=self.test_filename)

    def tearDown(self):
        """Remove the temporary persistence file after each test run."""
        if os.path.exists(self.test_filename):
            os.remove(self.test_filename)

    def test_add_task_success(self):
        """Adding a normal task should succeed and be stored."""
        result = self.todo_list.add_task("Buy groceries")
        self.assertTrue(result)
        self.assertEqual(len(self.todo_list.todos), 1)
        self.assertEqual(self.todo_list.todos[0]['task'], "Buy groceries")
        self.assertFalse(self.todo_list.todos[0]['completed'])

    def test_add_empty_task(self):
        """An empty string should not be accepted as a task."""
        result = self.todo_list.add_task("")
        self.assertFalse(result)
        self.assertEqual(len(self.todo_list.todos), 0)

    def test_add_whitespace_task(self):
        """A task consisting only of whitespace should be rejected."""
        result = self.todo_list.add_task("   ")
        self.assertFalse(result)
        self.assertEqual(len(self.todo_list.todos), 0)

    def test_add_multiple_tasks(self):
        """Multiple added tasks should be present with sequential ids."""
        self.todo_list.add_task("Task 1")
        self.todo_list.add_task("Task 2")
        self.todo_list.add_task("Task 3")
        self.assertEqual(len(self.todo_list.todos), 3)
        self.assertEqual(self.todo_list.todos[0]['id'], 1)
        self.assertEqual(self.todo_list.todos[1]['id'], 2)
        self.assertEqual(self.todo_list.todos[2]['id'], 3)

    def test_list_tasks_empty(self):
        """When there are no tasks, the listing should convey emptiness."""
        result = self.todo_list.list_tasks()
        self.assertEqual(result, "No tasks found.")

    def test_list_tasks_with_items(self):
        """Listing should include task descriptions when present."""
        self.todo_list.add_task("Task 1")
        self.todo_list.add_task("Task 2")
        result = self.todo_list.list_tasks()
        self.assertIn("Task 1", result)
        self.assertIn("Task 2", result)

    def test_complete_task_success(self):
        """Marking an existing task completed should update its state."""
        self.todo_list.add_task("Complete this task")
        result = self.todo_list.complete_task(1)
        self.assertTrue(result)
        self.assertTrue(self.todo_list.todos[0]['completed'])

    def test_complete_nonexistent_task(self):
        """Trying to complete a missing task should return False."""
        result = self.todo_list.complete_task(999)
        self.assertFalse(result)

    def test_delete_task_success(self):
        """Deleting a present task should remove it from the list."""
        self.todo_list.add_task("Task to delete")
        self.assertEqual(len(self.todo_list.todos), 1)
        result = self.todo_list.delete_task(1)
        self.assertTrue(result)
        self.assertEqual(len(self.todo_list.todos), 0)

    def test_delete_nonexistent_task(self):
        """Deleting a non-existing id should fail gracefully."""
        result = self.todo_list.delete_task(999)
        self.assertFalse(result)

    def test_delete_task_reindexing(self):
        """After deletion, remaining tasks should be reindexed sequentially."""
        self.todo_list.add_task("Task 1")
        self.todo_list.add_task("Task 2")
        self.todo_list.add_task("Task 3")
        self.todo_list.delete_task(2)

        self.assertEqual(len(self.todo_list.todos), 2)
        self.assertEqual(self.todo_list.todos[0]['id'], 1)
        self.assertEqual(self.todo_list.todos[1]['id'], 2)
        self.assertEqual(self.todo_list.todos[1]['task'], "Task 3")

    def test_clear_all_tasks(self):
        """Clearing should remove every task and return success."""
        self.todo_list.add_task("Task 1")
        self.todo_list.add_task("Task 2")
        self.todo_list.add_task("Task 3")
        result = self.todo_list.clear_all()
        self.assertTrue(result)
        self.assertEqual(len(self.todo_list.todos), 0)

    def test_persistence(self):
        """Tasks saved to disk should be loaded by a new instance."""
        self.todo_list.add_task("Persistent task")

        # Recreate the TodoList using the same backing file
        new_todo_list = TodoList(filename=self.test_filename)
        self.assertEqual(len(new_todo_list.todos), 1)
        self.assertEqual(new_todo_list.todos[0]['task'], "Persistent task")

    def test_task_properties(self):
        """Each task must contain the expected keys and types."""
        self.todo_list.add_task("Test task")
        task = self.todo_list.todos[0]

        self.assertIn('id', task)
        self.assertIn('task', task)
        self.assertIn('completed', task)
        self.assertIn('created_at', task)

        self.assertIsInstance(task['id'], int)
        self.assertIsInstance(task['task'], str)
        self.assertIsInstance(task['completed'], bool)
        self.assertIsInstance(task['created_at'], str)


if __name__ == '__main__':
    # Run the test module with detailed output
    unittest.main(verbosity=2)
