/**
 * AI Controller - Handles incoming HTTP requests for AI queries
 * Validates input and delegates to the AI service
 */

const aiService = require('../services/aiService');

/**
 * Handle POST /api/query
 * Expects: { message: string, context?: Array }
 * Returns: { response: string }
 */
async function handleQuery(req, res) {
  try {
    const { message, context } = req.body;
    
    // Validate request body
    if (!message || typeof message !== 'string') {
      return res.status(400).json({
        error: 'Invalid request',
        detail: 'Request body must contain a non-empty "message" string'
      });
    }
    
    const trimmedMessage = message.trim();
    if (!trimmedMessage) {
      return res.status(400).json({
        error: 'Invalid request',
        detail: 'Message cannot be empty'
      });
    }
    
    // Call AI service (context is optional for conversation continuity)
    const response = await aiService.getAIResponse(trimmedMessage, context);
    
    res.json({ response });
  } catch (error) {
    console.error('AI query error:', error.message);
    
    res.status(500).json({
      error: 'Failed to get AI response',
      detail: error.message
    });
  }
}

module.exports = { handleQuery };
