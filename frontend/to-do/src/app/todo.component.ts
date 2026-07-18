import { Component, OnInit } from '@angular/core';
import { TodoService, Todo } from './todo.service';

@Component({
  selector: 'app-todo',
  templateUrl: './todo.component.html',
  styleUrls: ['./todo.component.css']
})
export class TodoComponent implements OnInit {
  todos: Todo[] = [];
  newTodo: Todo = { title: '', description: '', completed: false };
  editingTodo: Todo | null = null;
  isLoading = false;
  errorMessage = '';

  constructor(private todoService: TodoService) {}

  ngOnInit(): void {
    this.loadTodos();
  }

  loadTodos(): void {
    this.isLoading = true;
    this.errorMessage = '';
    this.todoService.getTodos().subscribe({
      next: (data) => {
        this.todos = data;
        this.isLoading = false;
      },
      error: (err) => {
        this.errorMessage = 'Failed to load todos. Please check if the backend is running.';
        this.isLoading = false;
        console.error('Error loading todos:', err);
      }
    });
  }

  addTodo(): void {
    if (!this.newTodo.title.trim()) {
      return;
    }

    this.todoService.createTodo(this.newTodo).subscribe({
      next: (createdTodo) => {
        this.todos.unshift(createdTodo);
        this.newTodo = { title: '', description: '', completed: false };
      },
      error: (err) => {
        this.errorMessage = 'Failed to create todo.';
        console.error('Error creating todo:', err);
      }
    });
  }

  startEdit(todo: Todo): void {
    this.editingTodo = { ...todo };
  }

  cancelEdit(): void {
    this.editingTodo = null;
  }

  saveEdit(): void {
    if (!this.editingTodo || !this.editingTodo.id) {
      return;
    }

    this.todoService.updateTodo(this.editingTodo.id, this.editingTodo).subscribe({
      next: (updatedTodo) => {
        const index = this.todos.findIndex(t => t.id === updatedTodo.id);
        if (index !== -1) {
          this.todos[index] = updatedTodo;
        }
        this.editingTodo = null;
      },
      error: (err) => {
        this.errorMessage = 'Failed to update todo.';
        console.error('Error updating todo:', err);
      }
    });
  }

  toggleComplete(todo: Todo): void {
    const updatedTodo = { ...todo, completed: !todo.completed };
    this.todoService.updateTodo(todo.id!, updatedTodo).subscribe({
      next: (result) => {
        const index = this.todos.findIndex(t => t.id === result.id);
        if (index !== -1) {
          this.todos[index] = result;
        }
      },
      error: (err) => {
        this.errorMessage = 'Failed to update todo status.';
        console.error('Error toggling todo:', err);
      }
    });
  }

  deleteTodo(id: number): void {
    if (!confirm('Are you sure you want to delete this todo?')) {
      return;
    }

    this.todoService.deleteTodo(id).subscribe({
      next: () => {
        this.todos = this.todos.filter(t => t.id !== id);
      },
      error: (err) => {
        this.errorMessage = 'Failed to delete todo.';
        console.error('Error deleting todo:', err);
      }
    });
  }
}
