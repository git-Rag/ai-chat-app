/**
 * ChatBox - Main chat UI component
 * Displays chat history, input field, and handles sending messages
 */

import { useState, useRef, useEffect } from 'react'
import { sendQuery } from '../services/api'
import './ChatBox.css'

export default function ChatBox() {
  const [messages, setMessages] = useState([])
  const [input, setInput] = useState('')
  const [isLoading, setIsLoading] = useState(false)
  const [error, setError] = useState(null)
  const messagesEndRef = useRef(null)

  // Auto-scroll to bottom when new messages arrive
  useEffect(() => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' })
  }, [messages])

  const handleSubmit = async (e) => {
    e.preventDefault()
    const trimmed = input.trim()
    if (!trimmed || isLoading) return

    // Add user message to chat
    const userMessage = { role: 'user', content: trimmed }
    setMessages((prev) => [...prev, userMessage])
    setInput('')
    setIsLoading(true)
    setError(null)

    try {
      const { response } = await sendQuery(trimmed)
      setMessages((prev) => [...prev, { role: 'assistant', content: response }])
    } catch (err) {
      setError(err.message || 'Something went wrong')
    } finally {
      setIsLoading(false)
    }
  }

  return (
    <div className="chat-container">
      <div className="chat-header">
        <h1>AI Chat</h1>
        <p className="chat-subtitle">Ask me anything — I explain clearly</p>
      </div>

      <div className="messages-area">
        {messages.length === 0 && !isLoading && (
          <div className="empty-state">
            <p>Start a conversation</p>
            <p className="empty-hint">Type a message below and press Enter or click Send</p>
          </div>
        )}

        {messages.map((msg, i) => (
          <div key={i} className={`message ${msg.role}`}>
            <span className="message-label">{msg.role === 'user' ? 'You' : 'AI'}</span>
            <p className="message-content">{msg.content}</p>
          </div>
        ))}

        {isLoading && (
          <div className="message assistant loading">
            <span className="message-label">AI</span>
            <div className="thinking">
              <span className="spinner"></span>
              <span>Thinking...</span>
            </div>
          </div>
        )}

        <div ref={messagesEndRef} />
      </div>

      {error && (
        <div className="error-banner">
          {error}
        </div>
      )}

      <form className="input-area" onSubmit={handleSubmit}>
        <input
          type="text"
          value={input}
          onChange={(e) => setInput(e.target.value)}
          placeholder="Type your message..."
          disabled={isLoading}
          autoFocus
        />
        <button type="submit" disabled={isLoading || !input.trim()}>
          Send
        </button>
      </form>
    </div>
  )
}
