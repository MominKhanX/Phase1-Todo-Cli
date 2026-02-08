"use client";

/**
 * Tasks hook for CRUD operations
 *
 * Provides:
 * - fetchTasks(), createTask(), updateTask(), deleteTask(), toggleComplete()
 * - tasks array state
 * - loading states for each operation
 * - error handling
 */

import { useState, useCallback } from "react";
import { tasksApi } from "@/lib/api";
import { Task, TaskCreateRequest, TaskUpdateRequest } from "@/lib/types";

interface UseTasksReturn {
  tasks: Task[];
  loading: boolean;
  creating: boolean;
  updating: number | null; // task ID being updated
  deleting: number | null; // task ID being deleted
  toggling: number | null; // task ID being toggled
  error: string | null;
  fetchTasks: (userId: string) => Promise<void>;
  createTask: (userId: string, data: TaskCreateRequest) => Promise<Task | null>;
  updateTask: (userId: string, taskId: number, data: TaskUpdateRequest) => Promise<Task | null>;
  deleteTask: (userId: string, taskId: number) => Promise<boolean>;
  toggleComplete: (userId: string, taskId: number) => Promise<Task | null>;
  clearError: () => void;
}

export function useTasks(): UseTasksReturn {
  // State
  const [tasks, setTasks] = useState<Task[]>([]);
  const [loading, setLoading] = useState(false);
  const [creating, setCreating] = useState(false);
  const [updating, setUpdating] = useState<number | null>(null);
  const [deleting, setDeleting] = useState<number | null>(null);
  const [toggling, setToggling] = useState<number | null>(null);
  const [error, setError] = useState<string | null>(null);

  // Clear error
  const clearError = useCallback(() => {
    setError(null);
  }, []);

  // Fetch all tasks
  const fetchTasks = useCallback(async (userId: string) => {
    setLoading(true);
    setError(null);

    try {
      const data = await tasksApi.list(userId);
      setTasks(data);
    } catch (err: any) {
      const message = err.response?.data?.detail || "Failed to load tasks";
      setError(message);
    } finally {
      setLoading(false);
    }
  }, []);

  // Create a new task
  const createTask = useCallback(async (userId: string, data: TaskCreateRequest): Promise<Task | null> => {
    setCreating(true);
    setError(null);

    try {
      const newTask = await tasksApi.create(userId, data);
      // Add to beginning of list (newest first)
      setTasks((prev) => [newTask, ...prev]);
      return newTask;
    } catch (err: any) {
      const message = err.response?.data?.detail || "Failed to create task";
      setError(message);
      return null;
    } finally {
      setCreating(false);
    }
  }, []);

  // Update a task
  const updateTask = useCallback(async (
    userId: string,
    taskId: number,
    data: TaskUpdateRequest
  ): Promise<Task | null> => {
    setUpdating(taskId);
    setError(null);

    try {
      const updatedTask = await tasksApi.update(userId, taskId, data);
      // Update task in list
      setTasks((prev) =>
        prev.map((task) => (task.id === taskId ? updatedTask : task))
      );
      return updatedTask;
    } catch (err: any) {
      const message = err.response?.data?.detail || "Failed to update task";
      setError(message);
      return null;
    } finally {
      setUpdating(null);
    }
  }, []);

  // Delete a task
  const deleteTask = useCallback(async (userId: string, taskId: number): Promise<boolean> => {
    setDeleting(taskId);
    setError(null);

    try {
      await tasksApi.delete(userId, taskId);
      // Remove from list
      setTasks((prev) => prev.filter((task) => task.id !== taskId));
      return true;
    } catch (err: any) {
      const message = err.response?.data?.detail || "Failed to delete task";
      setError(message);
      return false;
    } finally {
      setDeleting(null);
    }
  }, []);

  // Toggle task completion
  const toggleComplete = useCallback(async (userId: string, taskId: number): Promise<Task | null> => {
    setToggling(taskId);
    setError(null);

    // Optimistic update
    setTasks((prev) =>
      prev.map((task) =>
        task.id === taskId ? { ...task, completed: !task.completed } : task
      )
    );

    try {
      const updatedTask = await tasksApi.toggleComplete(userId, taskId);
      // Update with server response
      setTasks((prev) =>
        prev.map((task) => (task.id === taskId ? updatedTask : task))
      );
      return updatedTask;
    } catch (err: any) {
      // Revert optimistic update on error
      setTasks((prev) =>
        prev.map((task) =>
          task.id === taskId ? { ...task, completed: !task.completed } : task
        )
      );
      const message = err.response?.data?.detail || "Failed to toggle completion";
      setError(message);
      return null;
    } finally {
      setToggling(null);
    }
  }, []);

  return {
    tasks,
    loading,
    creating,
    updating,
    deleting,
    toggling,
    error,
    fetchTasks,
    createTask,
    updateTask,
    deleteTask,
    toggleComplete,
    clearError,
  };
}

export default useTasks;
