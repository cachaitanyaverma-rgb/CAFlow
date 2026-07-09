'use client'

import Sidebar from '@/components/layout/sidebar'
import Navbar from '@/components/layout/navbar'
import { Button } from '@/components/ui/button'
import { Input } from '@/components/ui/input'
import { Plus, Search } from 'lucide-react'
import { useState } from 'react'

export default function QueriesPage() {
  const [searchTerm, setSearchTerm] = useState('')
  const [queries] = useState([
    { id: 1, query: 'Clarification on Fixed Asset addition', status: 'raised', priority: 'high', raisedDate: '2024-02-10' },
    { id: 2, query: 'Inventory valuation method', status: 'responded', priority: 'medium', raisedDate: '2024-02-08' },
    { id: 3, query: 'Related party transaction documentation', status: 'closed', priority: 'high', raisedDate: '2024-02-01' },
  ])

  const getStatusColor = (status: string) => {
    const colors: { [key: string]: string } = {
      raised: 'bg-yellow-100 text-yellow-800',
      responded: 'bg-blue-100 text-blue-800',
      closed: 'bg-green-100 text-green-800',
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
                <h1 className="text-4xl font-bold text-gray-900 mb-2">Queries</h1>
                <p className="text-gray-600">Manage all queries and client communications</p>
              </div>
              <Button className="flex items-center gap-2">
                <Plus size={20} />
                Raise Query
              </Button>
            </div>

            {/* Search */}
            <div className="mb-6 flex gap-4">
              <div className="flex-1 relative">
                <Search className="absolute left-3 top-3 text-gray-400" size={20} />
                <Input
                  placeholder="Search queries..."
                  value={searchTerm}
                  onChange={(e) => setSearchTerm(e.target.value)}
                  className="pl-10"
                />
              </div>
            </div>

            {/* Queries Table */}
            <div className="bg-white rounded-lg shadow overflow-hidden">
              <table className="w-full">
                <thead className="bg-gray-50 border-b">
                  <tr>
                    <th className="px-6 py-4 text-left text-sm font-semibold">Query</th>
                    <th className="px-6 py-4 text-left text-sm font-semibold">Status</th>
                    <th className="px-6 py-4 text-left text-sm font-semibold">Priority</th>
                    <th className="px-6 py-4 text-left text-sm font-semibold">Raised On</th>
                    <th className="px-6 py-4 text-left text-sm font-semibold">Actions</th>
                  </tr>
                </thead>
                <tbody>
                  {queries.map((query) => (
                    <tr key={query.id} className="border-b hover:bg-gray-50">
                      <td className="px-6 py-4">{query.query}</td>
                      <td className="px-6 py-4">
                        <span className={`px-3 py-1 rounded-full text-xs font-medium ${getStatusColor(query.status)}`}>
                          {query.status}
                        </span>
                      </td>
                      <td className="px-6 py-4">
                        <span className={`px-3 py-1 rounded-full text-xs font-medium ${query.priority === 'high' ? 'bg-red-100 text-red-800' : 'bg-blue-100 text-blue-800'}`}>
                          {query.priority}
                        </span>
                      </td>
                      <td className="px-6 py-4">{query.raisedDate}</td>
                      <td className="px-6 py-4">
                        <Button variant="ghost" size="sm">View</Button>
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </div>
        </main>
      </div>
    </div>
  )
}