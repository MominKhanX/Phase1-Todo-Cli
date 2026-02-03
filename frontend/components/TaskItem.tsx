"use client";

/**
 * TaskItem Component (T29, T36, T37)
 *
 * Displays a single task with:
 * - Checkbox for completion toggle
 * - Title and description
 * - Edit and delete action buttons
 * - Loading states for each action
 * - Visual distinction for completed tasks
 * - Mobile responsive layout (stacked on small screens)
 * - Desktop responsive layout (side-by-side)
 */

import { Task } from "@/lib/types";
import { formatDueDate } from "@/lib/dateUtils";
import DueDateBadge from "./DueDateBadge";
import PriorityBadge from "./PriorityBadge";

interface TaskItemProps {
  task: Task;
  onToggle: (taskId: number) => void;
  onEdit: (task: Task) => void;
  onDelete: (taskId: number) => void;
  isToggling: boolean;
  isDeleting: boolean;
}

export default function TaskItem({
  task,
  onToggle,
  onEdit,
  onDelete,
  isToggling,
  isDeleting,
}: TaskItemProps) {
  const isDisabled = isToggling || isDeleting;
  const dueDateDisplay = formatDueDate(task.due_at);
  const isOverdue = dueDateDisplay?.isOverdue && !task.completed;

  return (
    <div
      className={`bg-white rounded-lg shadow p-4 transition-opacity ${
        task.completed ? "opacity-75" : ""
      } ${isDisabled ? "pointer-events-none" : ""} ${
        isOverdue ? "border-l-4 border-red-500" : ""
      }`}
    >
      <div className="flex items-start gap-3">
        {/* Completion checkbox */}
        <div className="flex items-center justify-center min-w-[44px] min-h-[44px]">
          <input
            type="checkbox"
            checked={task.completed}
            onChange={() => onToggle(task.id)}
            disabled={isDisabled}
            className={`h-5 w-5 text-blue-600 rounded cursor-pointer focus:ring-blue-500 ${
              isToggling ? "animate-pulse" : ""
            }`}
            aria-label={`Mark "${task.title}" as ${task.completed ? "incomplete" : "complete"}`}
          />
        </div>

        {/* Task content */}
        <div className="flex-1 min-w-0">
          <h3
            className={`font-medium text-gray-900 ${
              task.completed ? "line-through text-gray-500" : ""
            }`}
          >
            {task.title}
          </h3>
          {task.description && (
            <p className="text-gray-600 text-sm mt-1 line-clamp-2">
              {task.description}
            </p>
          )}
          {/* Priority and Due date badges */}
          <div className="flex items-center gap-2 mt-2">
            <PriorityBadge priority={task.priority} />
            <DueDateBadge dueAt={task.due_at} />
            <p className="text-gray-400 text-xs">
              Created {new Date(task.created_at).toLocaleDateString()}
            </p>
          </div>
        </div>

        {/* Action buttons */}
        <div className="flex gap-1">
          {/* Edit button */}
          <button
            onClick={() => onEdit(task)}
            disabled={isDisabled}
            className="text-gray-400 hover:text-blue-600 p-2 min-w-[44px] min-h-[44px] flex items-center justify-center rounded transition-colors disabled:opacity-50"
            title="Edit task"
            aria-label={`Edit "${task.title}"`}
          >
            <svg
              className="h-5 w-5"
              fill="none"
              viewBox="0 0 24 24"
              stroke="currentColor"
            >
              <path
                strokeLinecap="round"
                strokeLinejoin="round"
                strokeWidth={2}
                d="M11 5H6a2 2 0 00-2 2v11a2 2 0 002 2h11a2 2 0 002-2v-5m-1.414-9.414a2 2 0 112.828 2.828L11.828 15H9v-2.828l8.586-8.586z"
              />
            </svg>
          </button>

          {/* Delete button */}
          <button
            onClick={() => onDelete(task.id)}
            disabled={isDisabled}
            className={`text-gray-400 hover:text-red-600 p-2 min-w-[44px] min-h-[44px] flex items-center justify-center rounded transition-colors disabled:opacity-50 ${
              isDeleting ? "animate-pulse text-red-600" : ""
            }`}
            title="Delete task"
            aria-label={`Delete "${task.title}"`}
          >
            <svg
              className="h-5 w-5"
              fill="none"
              viewBox="0 0 24 24"
              stroke="currentColor"
            >
              <path
                strokeLinecap="round"
                strokeLinejoin="round"
                strokeWidth={2}
                d="M19 7l-.867 12.142A2 2 0 0116.138 21H7.862a2 2 0 01-1.995-1.858L5 7m5 4v6m4-6v6m1-10V4a1 1 0 00-1-1h-4a1 1 0 00-1 1v3M4 7h16"
              />
            </svg>
          </button>
        </div>
      </div>
    </div>
  );
}
