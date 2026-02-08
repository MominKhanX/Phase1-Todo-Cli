"use client";

/**
 * AuthForm component for login and signup
 *
 * Features:
 * - Toggle between login and signup modes
 * - Real-time validation
 * - Error message display
 * - Loading state during submission
 */

import { useState, FormEvent, useEffect } from "react";
import { useAuth } from "@/hooks/useAuth";
import { ValidationErrors } from "@/lib/types";

export default function AuthForm() {
  // Form mode state
  const [isSignUp, setIsSignUp] = useState(false);

  // Form data state
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [name, setName] = useState("");

  // Validation errors
  const [errors, setErrors] = useState<ValidationErrors>({});

  // Auth hook
  const { login, register, loading, error, clearError } = useAuth();

  // Clear errors when switching modes
  useEffect(() => {
    setErrors({});
    clearError();
  }, [isSignUp, clearError]);

  // Validate form fields
  const validate = (): boolean => {
    const newErrors: ValidationErrors = {};

    // Email validation
    if (!email) {
      newErrors.email = "Email is required";
    } else if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) {
      newErrors.email = "Please enter a valid email";
    }

    // Password validation
    if (!password) {
      newErrors.password = "Password is required";
    } else if (password.length < 8) {
      newErrors.password = "Password must be at least 8 characters";
    }

    // Name validation (signup only)
    if (isSignUp && !name.trim()) {
      newErrors.name = "Name is required";
    }

    setErrors(newErrors);
    return Object.keys(newErrors).length === 0;
  };

  // Handle form submission
  const handleSubmit = async (e: FormEvent) => {
    e.preventDefault();

    if (!validate()) return;

    try {
      if (isSignUp) {
        await register({ email, password, name });
      } else {
        await login({ email, password });
      }
    } catch {
      // Error is handled by the hook
    }
  };

  // Check if form is valid (for button disabled state)
  const isFormValid = () => {
    if (!email || !password || password.length < 8) return false;
    if (isSignUp && !name.trim()) return false;
    return true;
  };

  return (
    <div className="card">
      {/* Mode toggle */}
      <div className="flex mb-6 border-b">
        <button
          type="button"
          className={`flex-1 pb-3 text-center font-medium transition-colors ${
            !isSignUp
              ? "text-blue-600 border-b-2 border-blue-600"
              : "text-gray-500 hover:text-gray-700"
          }`}
          onClick={() => setIsSignUp(false)}
        >
          Login
        </button>
        <button
          type="button"
          className={`flex-1 pb-3 text-center font-medium transition-colors ${
            isSignUp
              ? "text-blue-600 border-b-2 border-blue-600"
              : "text-gray-500 hover:text-gray-700"
          }`}
          onClick={() => setIsSignUp(true)}
        >
          Sign Up
        </button>
      </div>

      {/* Error message from API */}
      {error && (
        <div className="mb-4 p-3 bg-red-50 border border-red-200 rounded-lg text-red-700 text-sm">
          {error}
        </div>
      )}

      <form onSubmit={handleSubmit} className="space-y-4">
        {/* Name field (signup only) */}
        {isSignUp && (
          <div>
            <label
              htmlFor="name"
              className="block text-sm font-medium text-gray-700 mb-1"
            >
              Name
            </label>
            <input
              type="text"
              id="name"
              value={name}
              onChange={(e) => setName(e.target.value)}
              className={`input ${errors.name ? "input-error" : ""}`}
              placeholder="Enter your name"
              disabled={loading}
            />
            {errors.name && <p className="error-message">{errors.name}</p>}
          </div>
        )}

        {/* Email field */}
        <div>
          <label
            htmlFor="email"
            className="block text-sm font-medium text-gray-700 mb-1"
          >
            Email
          </label>
          <input
            type="email"
            id="email"
            value={email}
            onChange={(e) => setEmail(e.target.value)}
            className={`input ${errors.email ? "input-error" : ""}`}
            placeholder="Enter your email"
            disabled={loading}
          />
          {errors.email && <p className="error-message">{errors.email}</p>}
        </div>

        {/* Password field */}
        <div>
          <label
            htmlFor="password"
            className="block text-sm font-medium text-gray-700 mb-1"
          >
            Password
          </label>
          <input
            type="password"
            id="password"
            value={password}
            onChange={(e) => setPassword(e.target.value)}
            className={`input ${errors.password ? "input-error" : ""}`}
            placeholder="Enter your password"
            disabled={loading}
          />
          {errors.password && (
            <p className="error-message">{errors.password}</p>
          )}
          {isSignUp && !errors.password && (
            <p className="text-gray-500 text-xs mt-1">
              Must be at least 8 characters
            </p>
          )}
        </div>

        {/* Submit button */}
        <button
          type="submit"
          disabled={loading || !isFormValid()}
          className="w-full btn btn-primary py-3 min-h-[44px]"
        >
          {loading ? (
            <span className="flex items-center justify-center">
              <svg
                className="animate-spin h-5 w-5 mr-2"
                viewBox="0 0 24 24"
                fill="none"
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
                  d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4z"
                />
              </svg>
              {isSignUp ? "Creating account..." : "Signing in..."}
            </span>
          ) : isSignUp ? (
            "Create Account"
          ) : (
            "Sign In"
          )}
        </button>
      </form>
    </div>
  );
}
