'use client'

import { useEffect, useState } from 'react'
import { Bell, User, Settings } from 'lucide-react'

export default function Navbar() {
  const [userName, setUserName] = useState('User')

  useEffect(() => {
    // Get user info from localStorage or API
    const storedUser = localStorage.getItem('user')
    if (storedUser) {
      const user = JSON.parse(storedUser)
      setUserName(user.full_name || 'User')
    }
  }, [])

  return (
    <nav className="bg-white border-b border-gray-200 px-6 py-4">
      <div className="flex items-center justify-between">
        <div>
          <h2 className="text-lg font-semibold text-gray-900">CAFlow</h2>
        </div>

        <div className="flex items-center gap-6">
          <button className="relative text-gray-600 hover:text-gray-900">
            <Bell size={20} />
            <span className="absolute -top-2 -right-2 bg-red-500 text-white text-xs rounded-full w-5 h-5 flex items-center justify-center">
              3
            </span>
          </button>

          <button className="flex items-center gap-2 text-gray-600 hover:text-gray-900">
            <User size={20} />
            <span className="text-sm">{userName}</span>
          </button>

          <button className="text-gray-600 hover:text-gray-900">
            <Settings size={20} />
          </button>
        </div>
      </div>
    </nav>
  )
}