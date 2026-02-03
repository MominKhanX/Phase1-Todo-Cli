"use client";

import { useEffect } from "react";
import { useRouter } from "next/navigation";
import AuthForm from "@/components/AuthForm";
import { getToken } from "@/lib/auth";

export default function Home() {
  const router = useRouter();

  // Redirect to dashboard if already authenticated
  useEffect(() => {
    const token = getToken();
    if (token) {
      router.push("/dashboard");
    }
  }, [router]);

  return (
    <main className="min-h-screen flex items-center justify-center px-4">
      <div className="w-full max-w-md">
        <div className="text-center mb-8">
          <h1 className="text-3xl font-bold text-gray-900">Todo App</h1>
          <p className="text-gray-600 mt-2">
            Manage your tasks with ease
          </p>
        </div>
        <AuthForm />
      </div>
    </main>
  );
}
