"use client";

/**
 * QuickAddBar Component - Quick task entry with natural language parsing
 *
 * Features:
 * - Fixed bottom position for easy access
 * - Natural language parsing for dates, priorities, and tags
 * - Submit on Enter key or button click
 * - Toast feedback for success/error
 * - Integrates with existing task creation API
 *
 * Example inputs:
 * - "Buy milk tomorrow p1 #shopping"
 * - "Meeting next Monday p2 #work"
 * - "Call mom at 3pm"
 */

import { useState, FormEvent, KeyboardEvent } from "react";
import { tasksApi } from "@/lib/api";
import { TaskCreateRequest } from "@/lib/types";
import { parseQuickAdd } from "@/lib/quickAddParser";

interface QuickAddBarProps {
  userId: string;
  onTaskCreated?: () => void;
  /** Optional toast function from parent */
  showToast?: (message: string, type: "success" | "error") => void;
}

export default function QuickAddBar({ userId, onTaskCreated, showToast }: QuickAddBarProps) {
  const [input, setInput] = useState("");
  const [isSubmitting, setIsSubmitting] = useState(false);

  const handleSubmit = async (e?: FormEvent) => {
    e?.preventDefault();

    // T12: Handle empty/whitespace input
    const trimmed = input.trim();
    if (!trimmed) return;

    // Prevent double submission
    if (isSubmitting) return;

    setIsSubmitting(true);

    try {
      // T09: Parse the input using natural language parser
      const parsed = parseQuickAdd(trimmed);

      // Build task data from parsed result
      const taskData: TaskCreateRequest = {
        title: parsed.title,
        priority: parsed.priority,
      };

      // Add due date if parsed
      if (parsed.due_at) {
        taskData.due_at = parsed.due_at.toISOString();
      }

      // T11: Store tags in description as JSON if present
      if (parsed.tags.length > 0) {
        taskData.description = JSON.stringify({ tags: parsed.tags });
      }

      await tasksApi.create(userId, taskData);

      // Clear input on success
      setInput("");

      // T10: Show success toast
      showToast?.("Task created!", "success");

      // Notify parent to refresh task list
      onTaskCreated?.();
    } catch (error) {
      // T10: Show error toast, preserve input for retry
      console.error("Failed to create task:", error);
      showToast?.("Failed to create task. Please try again.", "error");
      // Input is preserved (not cleared) on error
    } finally {
      setIsSubmitting(false);
    }
  };

  const handleKeyDown = (e: KeyboardEvent<HTMLInputElement>) => {
    if (e.key === "Enter") {
      e.preventDefault();
      handleSubmit();
    }
  };

  return (
    <div className="fixed bottom-0 left-0 right-0 z-40 bg-white shadow-lg border-t border-gray-200 px-3 sm:px-4 py-2 sm:py-3 safe-area-inset-bottom">
      <div className="max-w-4xl mx-auto flex items-center gap-2 sm:gap-3">
        <input
          type="text"
          value={input}
          onChange={(e) => setInput(e.target.value)}
          onKeyDown={handleKeyDown}
          disabled={isSubmitting}
          placeholder='Add a task... "Buy milk tomorrow p1 #shopping"'
          aria-label="Quick add task"
          className="flex-1 bg-transparent text-base sm:text-lg placeholder-gray-400 focus:outline-none disabled:opacity-50 min-w-0"
        />
        <button
          type="button"
          onClick={() => handleSubmit()}
          disabled={isSubmitting}
          className="px-3 sm:px-4 py-2 bg-blue-500 hover:bg-blue-600 active:bg-blue-700 text-white rounded-lg font-medium transition-colors disabled:opacity-50 min-w-[72px] sm:min-w-[80px] min-h-[44px] flex-shrink-0"
        >
          {isSubmitting ? "Adding..." : "Add"}
        </button>
      </div>
    </div>
  );
}
