'use client';

/**
 * PrioritySelector Component
 *
 * Horizontal button group for selecting task priority (P1-P4):
 * - P1 (Critical/Urgent) - Red
 * - P2 (High) - Orange
 * - P3 (Medium) - Blue
 * - P4 (Low) - Gray (default)
 *
 * Touch-friendly with minimum 44px height for accessibility.
 */

import { getPriorityConfig } from '@/lib/priorityUtils';

interface PrioritySelectorProps {
  selected: number;
  onChange: (priority: number) => void;
  disabled?: boolean;
}

export default function PrioritySelector({
  selected,
  onChange,
  disabled = false
}: PrioritySelectorProps) {
  return (
    <div className="flex gap-2">
      {[1, 2, 3, 4].map((p) => {
        const config = getPriorityConfig(p);
        const isSelected = selected === p;
        return (
          <button
            key={p}
            type="button"
            onClick={() => onChange(p)}
            disabled={disabled}
            className={`flex-1 min-w-[60px] min-h-[44px] rounded-lg font-medium transition-colors ${
              isSelected
                ? config.selectedBg
                : `${config.bgClass} ${config.colorClass} ${config.hoverBg}`
            } disabled:opacity-50 disabled:cursor-not-allowed`}
          >
            <span className="flex items-center justify-center gap-1">
              <svg className="w-4 h-4" fill="currentColor" viewBox="0 0 20 20">
                <path d="M3 6a1 1 0 011-1h12a1 1 0 110 2H4a1 1 0 01-1-1zm0 4a1 1 0 011-1h12a1 1 0 110 2H4a1 1 0 01-1-1zm0 4a1 1 0 011-1h6a1 1 0 110 2H4a1 1 0 01-1-1z" />
              </svg>
              {config.label}
            </span>
          </button>
        );
      })}
    </div>
  );
}
