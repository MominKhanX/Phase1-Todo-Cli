"use client";

/**
 * Dashboard header component
 *
 * Displays:
 * - Application title
 * - User name
 * - Logout button
 */

import { useAuth } from "@/hooks/useAuth";

export default function Header() {
  const { userName, logout, loading } = useAuth();

  return (
    <header className="bg-white shadow-sm border-b">
      <div className="max-w-4xl mx-auto px-4 py-4">
        <div className="flex items-center justify-between">
          {/* App title */}
          <h1 className="text-xl font-bold text-gray-900">Todo App</h1>

          {/* User info and logout */}
          <div className="flex items-center space-x-4">
            {/* User name */}
            {userName && (
              <span className="text-gray-600 hidden sm:inline">
                Hello, <span className="font-medium">{userName}</span>
              </span>
            )}

            {/* Logout button */}
            <button
              onClick={logout}
              disabled={loading}
              className="btn btn-secondary min-h-[44px] min-w-[44px]"
            >
              {loading ? "..." : "Logout"}
            </button>
          </div>
        </div>
      </div>
    </header>
  );
}
