/**
 * App - Root component
 * Renders the main ChatBox component
 */

import ChatBox from './components/ChatBox'
import './App.css'

export default function App() {
  return (
    <main className="app">
      <ChatBox />
    </main>
  )
}
