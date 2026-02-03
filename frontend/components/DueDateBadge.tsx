'use client';

/**
 * DueDateBadge Component (T15)
 *
 * Displays relative time for task due dates with color coding:
 * - Red: Overdue tasks
 * - Amber: Due today
 * - Blue: Due tomorrow
 * - Gray: Future or no due date
 *
 * Returns null if no due date (hides badge).
 */

import { formatDueDate } from '@/lib/dateUtils';

interface DueDateBadgeProps {
  dueAt: string | null;
}

export default function DueDateBadge({ dueAt }: DueDateBadgeProps) {
  const display = formatDueDate(dueAt);
  if (!display) return null;

  return (
    <span
      className={`inline-flex items-center gap-1 px-2 py-0.5 rounded text-xs font-medium ${display.colorClass} ${display.bgClass}`}
    >
      <svg className="w-3 h-3" fill="none" viewBox="0 0 24 24" stroke="currentColor">
        <path
          strokeLinecap="round"
          strokeLinejoin="round"
          strokeWidth={2}
          d="M12 8v4l3 3m6-3a9 9 0 11-18 0 9 9 0 0118 0z"
        />
      </svg>
      {display.text}
    </span>
  );
}
