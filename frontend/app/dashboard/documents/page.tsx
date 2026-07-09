'use client'

import Sidebar from '@/components/layout/sidebar'
import Navbar from '@/components/layout/navbar'
import { Button } from '@/components/ui/button'
import { Input } from '@/components/ui/input'
import { Plus, Search } from 'lucide-react'
import { useState } from 'react'

export default function DocumentsPage() {
  const [searchTerm, setSearchTerm] = useState('')
  const [documents] = useState([
    { id: 1, name: 'Trial Balance 2024', type: 'trial_balance', size: '2.3 MB', uploadedAt: '2024-01-15' },
    { id: 2, name: 'Bank Statements', type: 'bank_statement', size: '5.1 MB', uploadedAt: '2024-01-14' },
    { id: 3, name: 'Ledgers', type: 'ledger', size: '8.7 MB', uploadedAt: '2024-01-13' },
  ])

  return (
    <div className="flex h-screen bg-gray-100">
      <Sidebar />
      <div className="flex-1 flex flex-col">
        <Navbar />
        <main className="flex-1 overflow-auto">
          <div className="container mx-auto p-8">
            <div className="mb-8 flex justify-between items-center">
              <div>
                <h1 className="text-4xl font-bold text-gray-900 mb-2">Documents</h1>
                <p className="text-gray-600">Upload and manage all your documents</p>
              </div>
              <Button className="flex items-center gap-2">
                <Plus size={20} />
                Upload Document
              </Button>
            </div>

            {/* Search */}
            <div className="mb-6 flex gap-4">
              <div className="flex-1 relative">
                <Search className="absolute left-3 top-3 text-gray-400" size={20} />
                <Input
                  placeholder="Search documents..."
                  value={searchTerm}
                  onChange={(e) => setSearchTerm(e.target.value)}
                  className="pl-10"
                />
              </div>
            </div>

            {/* Documents List */}
            <div className="bg-white rounded-lg shadow overflow-hidden">
              <table className="w-full">
                <thead className="bg-gray-50 border-b">
                  <tr>
                    <th className="px-6 py-4 text-left text-sm font-semibold">Name</th>
                    <th className="px-6 py-4 text-left text-sm font-semibold">Type</th>
                    <th className="px-6 py-4 text-left text-sm font-semibold">Size</th>
                    <th className="px-6 py-4 text-left text-sm font-semibold">Uploaded</th>
                    <th className="px-6 py-4 text-left text-sm font-semibold">Actions</th>
                  </tr>
                </thead>
                <tbody>
                  {documents.map((doc) => (
                    <tr key={doc.id} className="border-b hover:bg-gray-50">
                      <td className="px-6 py-4">{doc.name}</td>
                      <td className="px-6 py-4">
                        <span className="px-2 py-1 bg-blue-100 text-blue-800 rounded text-xs">{doc.type}</span>
                      </td>
                      <td className="px-6 py-4">{doc.size}</td>
                      <td className="px-6 py-4">{doc.uploadedAt}</td>
                      <td className="px-6 py-4">
                        <Button variant="ghost" size="sm">Download</Button>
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