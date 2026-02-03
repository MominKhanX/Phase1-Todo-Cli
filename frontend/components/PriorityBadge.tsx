'use client';

/**
 * PriorityBadge Component
 *
 * Compact inline badge displaying task priority with color coding:
 * - P1: Red (Critical/Urgent)
 * - P2: Orange (High)
 * - P3: Blue (Medium)
 * - P4: Gray (Low)
 *
 * Similar styling to DueDateBadge for visual consistency.
 */

import { getPriorityConfig } from '@/lib/priorityUtils';

interface PriorityBadgeProps {
  priority: number;
}

export default function PriorityBadge({ priority }: PriorityBadgeProps) {
  const config = getPriorityConfig(priority);

  return (
    <span
      className={`inline-flex items-center gap-1 px-2 py-0.5 rounded text-xs font-medium ${config.colorClass} ${config.bgClass}`}
    >
      <svg className="w-3 h-3" fill="currentColor" viewBox="0 0 20 20">
        <path d="M3 6a1 1 0 011-1h12a1 1 0 110 2H4a1 1 0 01-1-1zm0 4a1 1 0 011-1h12a1 1 0 110 2H4a1 1 0 01-1-1zm0 4a1 1 0 011-1h6a1 1 0 110 2H4a1 1 0 01-1-1z" />
      </svg>
      {config.label}
    </span>
  );
}
