"use client";

/**
 * Dashboard layout with protected route logic
 *
 * Features:
 * - Checks for authentication token on mount
 * - Redirects to login if not authenticated
 * - Shows loading state during auth check
 * - Renders Header for authenticated users
 */

import { useEffect, useState } from "react";
import { useRouter } from "next/navigation";
import Header from "@/components/Header";
import { getToken, getUserId } from "@/lib/auth";

export default function DashboardLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  const router = useRouter();
  const [isChecking, setIsChecking] = useState(true);
  const [isAuthorized, setIsAuthorized] = useState(false);

  useEffect(() => {
    // Check for valid authentication
    const token = getToken();
    const userId = getUserId();

    if (!token || !userId) {
      // No token - redirect to login
      router.push("/");
      return;
    }

    // Token exists - allow access
    setIsAuthorized(true);
    setIsChecking(false);
  }, [router]);

  // Show loading state while checking authentication
  if (isChecking) {
    return (
      <div className="min-h-screen flex items-center justify-center bg-gray-50">
        <div className="text-center">
          <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-blue-600 mx-auto"></div>
          <p className="mt-4 text-gray-600">Loading...</p>
        </div>
      </div>
    );
  }

  // Show nothing if not authorized (redirect will happen)
  if (!isAuthorized) {
    return null;
  }

  // Render dashboard layout for authenticated users
  return (
    <div className="min-h-screen bg-gray-50">
      <Header />
      <main className="max-w-4xl mx-auto px-4 py-6">{children}</main>
    </div>
  );
}
