'use client'

import { useState, useEffect } from 'react'
import Sidebar from '@/components/layout/sidebar'
import Navbar from '@/components/layout/navbar'
import { Button } from '@/components/ui/button'
import { Input } from '@/components/ui/input'
import { Plus, Search } from 'lucide-react'
import { engagementsAPI } from '@/lib/api/endpoints'

export default function EngagementsPage() {
  const [engagements, setEngagements] = useState([])
  const [isLoading, setIsLoading] = useState(false)
  const [searchTerm, setSearchTerm] = useState('')
  const [isAddingEngagement, setIsAddingEngagement] = useState(false)
  const [formData, setFormData] = useState({
    client_id: '',
    engagement_type: 'statutory_audit',
    financial_year: '2024-25',
    due_date: '',
    priority: 'medium',
  })

  useEffect(() => {
    loadEngagements()
  }, [])

  const loadEngagements = async () => {
    setIsLoading(true)
    try {
      const response = await engagementsAPI.list()
      setEngagements(response.data)
    } catch (error) {
      console.error('Failed to load engagements:', error)
    } finally {
      setIsLoading(false)
    }
  }

  const handleAddEngagement = async (e: React.FormEvent) => {
    e.preventDefault()
    try {
      await engagementsAPI.create(formData)
      setFormData({
        client_id: '',
        engagement_type: 'statutory_audit',
        financial_year: '2024-25',
        due_date: '',
        priority: 'medium',
      })
      setIsAddingEngagement(false)
      loadEngagements()
    } catch (error) {
      console.error('Failed to add engagement:', error)
    }
  }

  const getStatusColor = (status: string) => {
    const colors: { [key: string]: string } = {
      draft: 'bg-gray-100 text-gray-800',
      in_progress: 'bg-blue-100 text-blue-800',
      review: 'bg-yellow-100 text-yellow-800',
      completed: 'bg-green-100 text-green-800',
    }
    return colors[status] || 'bg-gray-100 text-gray-800'
  }

  const filteredEngagements = engagements.filter((eng: any) =>
    eng.engagement_id.toLowerCase().includes(searchTerm.toLowerCase())
  )

  return (
    <div className="flex h-screen bg-gray-100">
      <Sidebar />
      <div className="flex-1 flex flex-col">
        <Navbar />
        <main className="flex-1 overflow-auto">
          <div className="container mx-auto p-8">
            <div className="mb-8 flex justify-between items-center">
              <div>
                <h1 className="text-4xl font-bold text-gray-900 mb-2">Engagements</h1>
                <p className="text-gray-600">Manage all your engagements and workflows</p>
              </div>
              <Button
                onClick={() => setIsAddingEngagement(!isAddingEngagement)}
                className="flex items-center gap-2"
              >
                <Plus size={20} />
                Create Engagement
              </Button>
            </div>

            {isAddingEngagement && (
              <div className="bg-white rounded-lg shadow p-6 mb-8">
                <h2 className="text-2xl font-bold mb-6">Create New Engagement</h2>
                <form onSubmit={handleAddEngagement} className="space-y-4">
                  <div className="grid grid-cols-2 gap-4">
                    <div>
                      <label className="block text-sm font-medium mb-2">Client ID</label>
                      <Input
                        value={formData.client_id}
                        onChange={(e) => setFormData({ ...formData, client_id: e.target.value })}
                        placeholder="Client ID"
                        required
                      />
                    </div>
                    <div>
                      <label className="block text-sm font-medium mb-2">Engagement Type</label>
                      <select
                        value={formData.engagement_type}
                        onChange={(e) => setFormData({ ...formData, engagement_type: e.target.value })}
                        className="w-full px-3 py-2 border border-gray-300 rounded-md"
                      >
                        <option value="statutory_audit">Statutory Audit</option>
                        <option value="gst_compliance">GST Compliance</option>
                        <option value="tax_audit">Tax Audit</option>
                        <option value="ifc">IFC</option>
                      </select>
                    </div>
                    <div>
                      <label className="block text-sm font-medium mb-2">Financial Year</label>
                      <Input
                        value={formData.financial_year}
                        onChange={(e) => setFormData({ ...formData, financial_year: e.target.value })}
                        placeholder="2024-25"
                      />
                    </div>
                    <div>
                      <label className="block text-sm font-medium mb-2">Due Date</label>
                      <Input
                        type="date"
                        value={formData.due_date}
                        onChange={(e) => setFormData({ ...formData, due_date: e.target.value })}
                      />
                    </div>
                    <div>
                      <label className="block text-sm font-medium mb-2">Priority</label>
                      <select
                        value={formData.priority}
                        onChange={(e) => setFormData({ ...formData, priority: e.target.value })}
                        className="w-full px-3 py-2 border border-gray-300 rounded-md"
                      >
                        <option value="low">Low</option>
                        <option value="medium">Medium</option>
                        <option value="high">High</option>
                        <option value="critical">Critical</option>
                      </select>
                    </div>
                  </div>
                  <div className="flex gap-2">
                    <Button type="submit">Create Engagement</Button>
                    <Button
                      type="button"
                      variant="outline"
                      onClick={() => setIsAddingEngagement(false)}
                    >
                      Cancel
                    </Button>
                  </div>
                </form>
              </div>
            )}

            {/* Search */}
            <div className="mb-6 flex gap-4">
              <div className="flex-1 relative">
                <Search className="absolute left-3 top-3 text-gray-400" size={20} />
                <Input
                  placeholder="Search engagements..."
                  value={searchTerm}
                  onChange={(e) => setSearchTerm(e.target.value)}
                  className="pl-10"
                />
              </div>
            </div>

            {/* Engagements Grid */}
            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
              {isLoading ? (
                <div className="col-span-full text-center py-8">Loading...</div>
              ) : filteredEngagements.length > 0 ? (
                filteredEngagements.map((engagement: any) => (
                  <div key={engagement.id} className="bg-white rounded-lg shadow p-6 hover:shadow-lg transition">
                    <div className="mb-4">
                      <h3 className="text-lg font-semibold">{engagement.engagement_id}</h3>
                      <p className="text-sm text-gray-600">{engagement.engagement_type}</p>
                    </div>
                    <div className="space-y-2 mb-4">
                      <p className="text-sm">
                        <span className="font-medium">FY:</span> {engagement.financial_year}
                      </p>
                      <p className="text-sm">
                        <span className="font-medium">Due:</span> {engagement.due_date}
                      </p>
                    </div>
                    <div className="flex justify-between items-center">
                      <span className={`px-3 py-1 rounded-full text-xs font-medium ${getStatusColor(engagement.status)}`}>
                        {engagement.status}
                      </span>
                      <Button variant="ghost" size="sm">View</Button>
                    </div>
                  </div>
                ))
              ) : (
                <div className="col-span-full text-center py-8 text-gray-500">No engagements found</div>
              )}
            </div>
          </div>
        </main>
      </div>
    </div>
  )
}