/**
 * API Service - Handles communication with the backend
 * All API calls to the Node.js server go through here
 */

// Backend API URL - change if your backend runs on a different host/port
const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:5000';

/**
 * Send a message to the AI and get a response
 * @param {string} message - The user's message
 * @returns {Promise<{ response: string }>} - Object containing the AI's response
 */
export async function sendQuery(message) {
  const response = await fetch(`${API_BASE_URL}/api/query`, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
    },
    body: JSON.stringify({ message }),
  });

  if (!response.ok) {
    const errorData = await response.json().catch(() => ({}));
    throw new Error(
      errorData.detail || errorData.error || `Request failed: ${response.status}`
    );
  }

  return response.json();
}
