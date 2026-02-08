"use client";

/**
 * Authentication hook for managing user auth state
 *
 * Provides:
 * - login(), register(), logout() functions
 * - isAuthenticated, userId, userName state
 * - loading state during async operations
 * - error handling for auth failures
 */

import { useState, useEffect, useCallback } from "react";
import { useRouter } from "next/navigation";
import { authApi } from "@/lib/api";
import {
  getToken,
  getUserId,
  getUserName,
  setAuth,
  clearAuth,
} from "@/lib/auth";
import { LoginRequest, RegisterRequest, AuthState } from "@/lib/types";

interface UseAuthReturn extends AuthState {
  login: (data: LoginRequest) => Promise<void>;
  register: (data: RegisterRequest) => Promise<void>;
  logout: () => void;
  error: string | null;
  clearError: () => void;
}

export function useAuth(): UseAuthReturn {
  const router = useRouter();

  // Auth state
  const [isAuthenticated, setIsAuthenticated] = useState(false);
  const [userId, setUserId] = useState<string | null>(null);
  const [userName, setUserName] = useState<string | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  // Initialize auth state from localStorage on mount
  useEffect(() => {
    const token = getToken();
    const storedUserId = getUserId();
    const storedUserName = getUserName();

    if (token && storedUserId) {
      setIsAuthenticated(true);
      setUserId(storedUserId);
      setUserName(storedUserName);
    }

    setLoading(false);
  }, []);

  // Clear error message
  const clearError = useCallback(() => {
    setError(null);
  }, []);

  // Login function
  const login = useCallback(async (data: LoginRequest) => {
    setLoading(true);
    setError(null);

    try {
      const response = await authApi.login(data);

      // Store auth data
      setAuth(response.access_token, response.user_id);

      // Update state
      setIsAuthenticated(true);
      setUserId(response.user_id);

      // Redirect to dashboard
      router.push("/dashboard");
    } catch (err: any) {
      const message =
        err.response?.data?.detail || "Login failed. Please try again.";
      setError(message);
      throw new Error(message);
    } finally {
      setLoading(false);
    }
  }, [router]);

  // Register function
  const register = useCallback(async (data: RegisterRequest) => {
    setLoading(true);
    setError(null);

    try {
      // First register the user
      const registerResponse = await authApi.register(data);

      // Then log them in automatically
      const loginResponse = await authApi.login({
        email: data.email,
        password: data.password,
      });

      // Store auth data with name from registration
      setAuth(
        loginResponse.access_token,
        loginResponse.user_id,
        registerResponse.name
      );

      // Update state
      setIsAuthenticated(true);
      setUserId(loginResponse.user_id);
      setUserName(registerResponse.name);

      // Redirect to dashboard
      router.push("/dashboard");
    } catch (err: any) {
      const message =
        err.response?.data?.detail || "Registration failed. Please try again.";
      setError(message);
      throw new Error(message);
    } finally {
      setLoading(false);
    }
  }, [router]);

  // Logout function
  const logout = useCallback(() => {
    clearAuth();
    setIsAuthenticated(false);
    setUserId(null);
    setUserName(null);
    router.push("/");
  }, [router]);

  return {
    isAuthenticated,
    userId,
    userName,
    loading,
    error,
    login,
    register,
    logout,
    clearError,
  };
}

export default useAuth;
