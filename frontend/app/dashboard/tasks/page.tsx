'use client'

import Sidebar from '@/components/layout/sidebar'
import Navbar from '@/components/layout/navbar'
import { Button } from '@/components/ui/button'
import { Input } from '@/components/ui/input'
import { Plus, Search } from 'lucide-react'
import { useState } from 'react'

export default function TasksPage() {
  const [searchTerm, setSearchTerm] = useState('')
  const [tasks] = useState([
    { id: 1, title: 'Prepare audit plan', status: 'in_progress', priority: 'high', dueDate: '2024-02-15' },
    { id: 2, title: 'Review financial statements', status: 'todo', priority: 'critical', dueDate: '2024-02-10' },
    { id: 3, title: 'Verify fixed assets', status: 'completed', priority: 'medium', dueDate: '2024-02-05' },
  ])

  const getStatusColor = (status: string) => {
    const colors: { [key: string]: string } = {
      todo: 'bg-gray-100 text-gray-800',
      in_progress: 'bg-blue-100 text-blue-800',
      completed: 'bg-green-100 text-green-800',
    }
    return colors[status] || 'bg-gray-100'
  }

  return (
    <div className="flex h-screen bg-gray-100">
      <Sidebar />
      <div className="flex-1 flex flex-col">
        <Navbar />
        <main className="flex-1 overflow-auto">
          <div className="container mx-auto p-8">
            <div className="mb-8 flex justify-between items-center">
              <div>
                <h1 className="text-4xl font-bold text-gray-900 mb-2">Tasks</h1>
                <p className="text-gray-600">Track and manage all your tasks</p>
              </div>
              <Button className="flex items-center gap-2">
                <Plus size={20} />
                Create Task
              </Button>
            </div>

            {/* Search */}
            <div className="mb-6 flex gap-4">
              <div className="flex-1 relative">
                <Search className="absolute left-3 top-3 text-gray-400" size={20} />
                <Input
                  placeholder="Search tasks..."
                  value={searchTerm}
                  onChange={(e) => setSearchTerm(e.target.value)}
                  className="pl-10"
                />
              </div>
            </div>

            {/* Tasks List */}
            <div className="space-y-4">
              {tasks.map((task) => (
                <div key={task.id} className="bg-white rounded-lg shadow p-6 flex justify-between items-center hover:shadow-lg transition">
                  <div>
                    <h3 className="text-lg font-semibold mb-2">{task.title}</h3>
                    <p className="text-sm text-gray-600">Due: {task.dueDate}</p>
                  </div>
                  <div className="flex items-center gap-4">
                    <span className={`px-3 py-1 rounded-full text-xs font-medium ${getStatusColor(task.status)}`}>
                      {task.status}
                    </span>
                    <span className="px-3 py-1 rounded-full text-xs font-medium bg-red-100 text-red-800">
                      {task.priority}
                    </span>
                  </div>
                </div>
              ))}
            </div>
          </div>
        </main>
      </div>
    </div>
  )
}