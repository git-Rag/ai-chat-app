/**
 * ChatMessage - MongoDB schema structure (optional)
 * Use this when you're ready to persist chat history to MongoDB
 * 
 * To enable:
 * 1. Install: npm install mongoose
 * 2. Add MONGODB_URI to .env
 * 3. Import and use in aiController.js
 */

// Example Mongoose schema - uncomment when using MongoDB
/*
const mongoose = require('mongoose');

const chatMessageSchema = new mongoose.Schema({
  role: { type: String, enum: ['user', 'assistant'], required: true },
  content: { type: String, required: true },
  createdAt: { type: Date, default: Date.now }
});

// Optional: session/conversation grouping
const conversationSchema = new mongoose.Schema({
  messages: [chatMessageSchema],
  createdAt: { type: Date, default: Date.now }
});

module.exports = mongoose.model('ChatMessage', chatMessageSchema);
*/

// For now, export a placeholder - structure exists for future use
module.exports = null;
