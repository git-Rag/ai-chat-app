/**
 * Database configuration (optional - for MongoDB)
 * 
 * To enable MongoDB:
 * 1. npm install mongoose
 * 2. Set MONGODB_URI in .env
 * 3. Call connectDB() in index.js before starting server
 */

/*
const mongoose = require('mongoose');

async function connectDB() {
  const uri = process.env.MONGODB_URI;
  if (!uri) {
    console.log('MongoDB not configured - skipping connection');
    return;
  }
  try {
    await mongoose.connect(uri);
    console.log('MongoDB connected');
  } catch (err) {
    console.error('MongoDB connection error:', err.message);
  }
}

module.exports = { connectDB };
*/
