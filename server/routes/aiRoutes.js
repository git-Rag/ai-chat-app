/**
 * AI Routes - Defines API endpoints for the chat application
 */

const express = require('express');
const aiController = require('../controllers/aiController');

const router = express.Router();

// POST /api/query - Send a message and get AI response
router.post('/query', aiController.handleQuery);

module.exports = router;
