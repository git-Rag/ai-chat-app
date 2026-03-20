/**
 * AI Service - Communicates with the Python FastAPI AI service
 * Forwards user messages and returns AI responses
 */

const axios = require('axios');

// AI service URL - configurable via environment variable
const AI_SERVICE_URL = process.env.AI_SERVICE_URL || 'http://localhost:8000';

/**
 * Sends a message to the AI service and returns the response
 * @param {string} message - The user's message
 * @param {Array} [context] - Optional chat history for conversation continuity
 * @returns {Promise<string>} - The AI's response
 */
async function getAIResponse(message, context = []) {
  try {
    const body = { message };
    if (context && Array.isArray(context) && context.length > 0) {
      body.context = context;
    }
    const response = await axios.post(`${AI_SERVICE_URL}/ai/query`, 
      body,
      { 
        timeout: 30000, // 30 second timeout
        headers: { 'Content-Type': 'application/json' }
      }
    );
    
    return response.data.response;
  } catch (error) {
    // Handle different error types
    if (error.response) {
      // AI service returned an error (4xx, 5xx)
      throw new Error(
        error.response.data?.detail || 
        `AI service error: ${error.response.status}`
      );
    }
    if (error.code === 'ECONNREFUSED') {
      throw new Error('Cannot connect to AI service. Is it running on port 8000?');
    }
    if (error.code === 'ETIMEDOUT') {
      throw new Error('AI service request timed out');
    }
    throw new Error(error.message || 'Failed to get AI response');
  }
}

module.exports = { getAIResponse };
