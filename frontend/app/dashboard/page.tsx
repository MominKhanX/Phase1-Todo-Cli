"use client";

/**
 * Dashboard page - Task Management (T32-T35, T36-T38)
 *
 * Features:
 * - Displays user's tasks using TaskList component
 * - Add new task with TaskForm modal (T32)
 * - Edit existing tasks (T33)
 * - Delete tasks with confirmation (T34)
 * - Toggle task completion (T35)
 * - Mobile responsive design (T36)
 * - Desktop responsive design (T37)
 * - Visual feedback with toast notifications (T38)
 */

import { useState, useEffect, useCallback } from "react";
import { getUserId, getUserName } from "@/lib/auth";
import { Task, TaskCreateRequest, TaskUpdateRequest } from "@/lib/types";
import { useTasks } from "@/hooks/useTasks";
import TaskList from "@/components/TaskList";
import TaskForm from "@/components/TaskForm";
import Toast, { useToast } from "@/components/Toast";
import QuickAddBar from "@/components/QuickAddBar";

export default function DashboardPage() {
  // User info
  const userId = getUserId();
  const userName = getUserName();

  // Task state from hook
  const {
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
  } = useTasks();

  // Toast state for visual feedback (T38)
  const { toast, showToast, hideToast } = useToast();

  // Modal state
  const [showForm, setShowForm] = useState(false);
  const [editingTask, setEditingTask] = useState<Task | null>(null);
  const [deleteConfirm, setDeleteConfirm] = useState<number | null>(null);

  // Fetch tasks on mount
  useEffect(() => {
    if (userId) {
      fetchTasks(userId);
    }
  }, [userId, fetchTasks]);

  // Handle add task
  const handleAddClick = useCallback(() => {
    setEditingTask(null);
    setShowForm(true);
    clearError();
  }, [clearError]);

  // Handle edit task
  const handleEditClick = useCallback((task: Task) => {
    setEditingTask(task);
    setShowForm(true);
    clearError();
  }, [clearError]);

  // Handle form submit (create or update)
  const handleFormSubmit = useCallback(
    async (data: TaskCreateRequest | TaskUpdateRequest) => {
      if (!userId) return;

      if (editingTask) {
        // Update existing task
        const result = await updateTask(userId, editingTask.id, data as TaskUpdateRequest);
        if (result) {
          setShowForm(false);
          setEditingTask(null);
          showToast("Task updated successfully", "success");
        }
      } else {
        // Create new task
        const result = await createTask(userId, data as TaskCreateRequest);
        if (result) {
          setShowForm(false);
          showToast("Task created successfully", "success");
        }
      }
    },
    [userId, editingTask, createTask, updateTask, showToast]
  );

  // Handle form close
  const handleFormClose = useCallback(() => {
    setShowForm(false);
    setEditingTask(null);
  }, []);

  // Handle delete click - show confirmation
  const handleDeleteClick = useCallback((taskId: number) => {
    setDeleteConfirm(taskId);
  }, []);

  // Handle delete confirm
  const handleDeleteConfirm = useCallback(async () => {
    if (!userId || deleteConfirm === null) return;

    const success = await deleteTask(userId, deleteConfirm);
    if (success) {
      setDeleteConfirm(null);
      showToast("Task deleted successfully", "success");
    }
  }, [userId, deleteConfirm, deleteTask, showToast]);

  // Handle delete cancel
  const handleDeleteCancel = useCallback(() => {
    setDeleteConfirm(null);
  }, []);

  // Handle toggle complete
  const handleToggle = useCallback(
    async (taskId: number) => {
      if (!userId) return;
      await toggleComplete(userId, taskId);
    },
    [userId, toggleComplete]
  );

  // Handle retry
  const handleRetry = useCallback(() => {
    if (userId) {
      fetchTasks(userId);
    }
  }, [userId, fetchTasks]);

  // Handle quick add task created (toast is shown by QuickAddBar itself)
  const handleQuickAddTaskCreated = useCallback(() => {
    if (userId) {
      fetchTasks(userId);
    }
  }, [userId, fetchTasks]);

  return (
    <div className="pb-20">
      {/* Toast notification (T38) */}
      {toast && (
        <Toast message={toast.message} type={toast.type} onClose={hideToast} />
      )}

      {/* Header with add button - responsive (T36/T37) */}
      <div className="flex flex-col sm:flex-row sm:justify-between sm:items-center gap-4 mb-6">
        <div>
          <h2 className="text-xl sm:text-2xl font-bold text-gray-900">My Tasks</h2>
          {userName && (
            <p className="text-gray-600 text-sm mt-1">
              Welcome back, {userName}!
            </p>
          )}
        </div>
        <button
          className="btn btn-primary w-full sm:w-auto"
          onClick={handleAddClick}
        >
          + Add Task
        </button>
      </div>

      {/* Task list */}
      <TaskList
        tasks={tasks}
        loading={loading}
        error={error}
        onToggle={handleToggle}
        onEdit={handleEditClick}
        onDelete={handleDeleteClick}
        onRetry={handleRetry}
        togglingId={toggling}
        deletingId={deleting}
      />

      {/* Add/Edit task modal */}
      {showForm && (
        <TaskForm
          task={editingTask}
          onSubmit={handleFormSubmit}
          onClose={handleFormClose}
          isSubmitting={creating || updating !== null}
        />
      )}

      {/* Quick Add Bar (Feature 004) */}
      {userId && (
        <QuickAddBar
          userId={userId}
          onTaskCreated={handleQuickAddTaskCreated}
          showToast={showToast}
        />
      )}

      {/* Delete confirmation modal - responsive (T36/T37) */}
      {deleteConfirm !== null && (
        <div
          className="fixed inset-0 bg-black bg-opacity-50 flex items-end sm:items-center justify-center p-0 sm:p-4 z-50"
          onClick={(e) => {
            if (e.target === e.currentTarget && deleting === null) {
              handleDeleteCancel();
            }
          }}
        >
          <div className="bg-white rounded-t-lg sm:rounded-lg shadow-xl w-full sm:max-w-sm p-6 safe-area-inset-bottom">
            <h3 className="text-lg font-bold text-gray-900 mb-2">
              Delete Task?
            </h3>
            <p className="text-gray-600 mb-6">
              Are you sure you want to delete this task? This action cannot be
              undone.
            </p>
            <div className="flex flex-col-reverse sm:flex-row gap-3">
              <button
                onClick={handleDeleteCancel}
                disabled={deleting !== null}
                className="flex-1 btn bg-gray-100 text-gray-700 hover:bg-gray-200 disabled:opacity-50"
              >
                Cancel
              </button>
              <button
                onClick={handleDeleteConfirm}
                disabled={deleting !== null}
                className="flex-1 btn bg-red-600 text-white hover:bg-red-700 disabled:opacity-50"
              >
                {deleting !== null ? (
                  <span className="flex items-center justify-center gap-2">
                    <svg
                      className="animate-spin h-4 w-4"
                      fill="none"
                      viewBox="0 0 24 24"
                    >
                      <circle
                        className="opacity-25"
                        cx="12"
                        cy="12"
                        r="10"
                        stroke="currentColor"
                        strokeWidth="4"
                      />
                      <path
                        className="opacity-75"
                        fill="currentColor"
                        d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"
                      />
                    </svg>
                    Deleting...
                  </span>
                ) : (
                  "Delete"
                )}
              </button>
            </div>
          </div>
        </div>
      )}
    </div>
  );
}
