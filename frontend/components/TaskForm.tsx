"use client";

/**
 * TaskForm Component (T30, T36, T37)
 *
 * Modal form for creating and editing tasks:
 * - Title input (required)
 * - Description textarea (optional)
 * - Submit and cancel buttons
 * - Loading state during submission
 * - Keyboard accessibility (Escape to close)
 * - Mobile responsive design (bottom sheet on mobile)
 * - Desktop responsive design (centered modal)
 */

import { useState, useEffect, useRef } from "react";
import { Task, TaskCreateRequest, TaskUpdateRequest } from "@/lib/types";
import DateTimePicker from "./DateTimePicker";
import PrioritySelector from "./PrioritySelector";

interface TaskFormProps {
  task?: Task | null; // If provided, edit mode; otherwise create mode
  onSubmit: (data: TaskCreateRequest | TaskUpdateRequest) => Promise<void>;
  onClose: () => void;
  isSubmitting: boolean;
}

export default function TaskForm({
  task,
  onSubmit,
  onClose,
  isSubmitting,
}: TaskFormProps) {
  const [title, setTitle] = useState(task?.title || "");
  const [description, setDescription] = useState(task?.description || "");
  const [dueAt, setDueAt] = useState<Date | null>(
    task?.due_at ? new Date(task.due_at) : null
  );
  const [priority, setPriority] = useState<number>(task?.priority ?? 4);
  const [error, setError] = useState<string | null>(null);
  const titleInputRef = useRef<HTMLInputElement>(null);

  const isEditMode = !!task;

  // Focus title input on mount
  useEffect(() => {
    titleInputRef.current?.focus();
  }, []);

  // Handle escape key to close
  useEffect(() => {
    const handleEscape = (e: KeyboardEvent) => {
      if (e.key === "Escape" && !isSubmitting) {
        onClose();
      }
    };
    window.addEventListener("keydown", handleEscape);
    return () => window.removeEventListener("keydown", handleEscape);
  }, [onClose, isSubmitting]);

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setError(null);

    // Validate
    const trimmedTitle = title.trim();
    if (!trimmedTitle) {
      setError("Title is required");
      return;
    }
    if (trimmedTitle.length > 200) {
      setError("Title must be 200 characters or less");
      return;
    }

    const data: TaskCreateRequest | TaskUpdateRequest = {
      title: trimmedTitle,
      description: description.trim() || undefined,
      due_at: dueAt ? dueAt.toISOString() : (isEditMode ? null : undefined),
      priority,
    };

    try {
      await onSubmit(data);
    } catch (err: any) {
      setError(err.message || "Failed to save task");
    }
  };

  return (
    <div
      className="fixed inset-0 bg-black bg-opacity-50 flex items-end sm:items-center justify-center p-0 sm:p-4 z-50"
      onClick={(e) => {
        if (e.target === e.currentTarget && !isSubmitting) {
          onClose();
        }
      }}
    >
      <div className="bg-white rounded-t-lg sm:rounded-lg shadow-xl w-full sm:max-w-md p-6 max-h-[90vh] overflow-y-auto">
        <h2 className="text-xl font-bold text-gray-900 mb-4">
          {isEditMode ? "Edit Task" : "Add New Task"}
        </h2>

        <form onSubmit={handleSubmit} className="space-y-4">
          {/* Error message */}
          {error && (
            <div className="bg-red-50 text-red-600 px-4 py-2 rounded-md text-sm">
              {error}
            </div>
          )}

          {/* Title input */}
          <div>
            <label
              htmlFor="title"
              className="block text-sm font-medium text-gray-700 mb-1"
            >
              Title <span className="text-red-500">*</span>
            </label>
            <input
              ref={titleInputRef}
              type="text"
              id="title"
              value={title}
              onChange={(e) => setTitle(e.target.value)}
              disabled={isSubmitting}
              placeholder="What needs to be done?"
              className="input-field"
              maxLength={200}
            />
          </div>

          {/* Description input */}
          <div>
            <label
              htmlFor="description"
              className="block text-sm font-medium text-gray-700 mb-1"
            >
              Description
            </label>
            <textarea
              id="description"
              value={description}
              onChange={(e) => setDescription(e.target.value)}
              disabled={isSubmitting}
              placeholder="Add more details (optional)"
              rows={3}
              className="input-field resize-none"
            />
          </div>

          {/* Due date picker (T16) */}
          <div>
            <label
              htmlFor="dueDate"
              className="block text-sm font-medium text-gray-700 mb-1"
            >
              Due Date
            </label>
            <DateTimePicker
              selected={dueAt}
              onChange={(date) => setDueAt(date)}
              disabled={isSubmitting}
              placeholder="Select due date (optional)"
            />
          </div>

          {/* Priority selector */}
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-1">
              Priority
            </label>
            <PrioritySelector
              selected={priority}
              onChange={(p) => setPriority(p)}
              disabled={isSubmitting}
            />
          </div>

          {/* Action buttons - responsive (T36) */}
          <div className="flex flex-col-reverse sm:flex-row gap-3 pt-2">
            <button
              type="button"
              onClick={onClose}
              disabled={isSubmitting}
              className="flex-1 btn bg-gray-100 text-gray-700 hover:bg-gray-200 disabled:opacity-50"
            >
              Cancel
            </button>
            <button
              type="submit"
              disabled={isSubmitting || !title.trim()}
              className="flex-1 btn btn-primary disabled:opacity-50"
            >
              {isSubmitting ? (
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
                  Saving...
                </span>
              ) : isEditMode ? (
                "Save Changes"
              ) : (
                "Add Task"
              )}
            </button>
          </div>
        </form>
      </div>
    </div>
  );
}
