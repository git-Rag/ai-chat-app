/**
 * Express Server - Main entry point for the AI Chat backend
 * Runs on port 5000 by default
 */

require('dotenv').config();
const express = require('express');
const cors = require('cors');
const aiRoutes = require('./routes/aiRoutes');

const app = express();
const PORT = process.env.PORT || 5000;

// Middleware
app.use(cors());                    // Enable CORS for frontend (different port)
app.use(express.json());            // Parse JSON request bodies

// Routes
app.use('/api', aiRoutes);

// Health check endpoint
app.get('/', (req, res) => {
  res.json({ status: 'ok', service: 'ai-chat-backend' });
});

// 404 handler
app.use((req, res) => {
  res.status(404).json({ error: 'Not found' });
});

// Start server
app.listen(PORT, () => {
  console.log(`Backend running at http://localhost:${PORT}`);
  console.log(`API endpoint: POST http://localhost:${PORT}/api/query`);
});
