'use client'

import { useEffect, useState } from 'react'
import { useRouter } from 'next/navigation'
import Sidebar from '@/components/layout/sidebar'
import Navbar from '@/components/layout/navbar'
import { Button } from '@/components/ui/button'
import { Plus } from 'lucide-react'

export default function DashboardPage() {
  const router = useRouter()
  const [isLoading, setIsLoading] = useState(true)

  useEffect(() => {
    // Check if user is authenticated
    const token = localStorage.getItem('access_token')
    if (!token) {
      router.push('/auth/login')
    } else {
      setIsLoading(false)
    }
  }, [])

  if (isLoading) {
    return <div className="flex items-center justify-center h-screen">Loading...</div>
  }

  return (
    <div className="flex h-screen bg-gray-100">
      <Sidebar />
      <div className="flex-1 flex flex-col">
        <Navbar />
        <main className="flex-1 overflow-auto">
          <div className="container mx-auto p-8">
            <div className="mb-8">
              <h1 className="text-4xl font-bold text-gray-900 mb-2">Dashboard</h1>
              <p className="text-gray-600">Welcome back to CAFlow</p>
            </div>

            {/* Quick Stats */}
            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6 mb-8">
              <StatCard title="Active Clients" value="24" color="blue" />
              <StatCard title="Active Engagements" value="12" color="green" />
              <StatCard title="Pending Documents" value="8" color="yellow" />
              <StatCard title="Open Queries" value="5" color="red" />
            </div>

            {/* Quick Actions */}
            <div className="bg-white rounded-lg shadow p-6 mb-8">
              <h2 className="text-2xl font-bold mb-4">Quick Actions</h2>
              <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
                <QuickActionButton icon="+" label="Add Client" />
                <QuickActionButton icon="+" label="Create Engagement" />
                <QuickActionButton icon="+" label="Upload Document" />
                <QuickActionButton icon="+" label="Generate LR" />
              </div>
            </div>

            {/* Recent Activity */}
            <div className="bg-white rounded-lg shadow p-6">
              <h2 className="text-2xl font-bold mb-4">Recent Activity</h2>
              <div className="space-y-4">
                <ActivityItem title="Client Added" description="New client 'ABC Pvt Ltd' added" time="2 hours ago" />
                <ActivityItem title="Engagement Created" description="Statutory Audit for Plum Broking" time="1 day ago" />
                <ActivityItem title="Document Uploaded" description="Trial Balance uploaded for XYZ Traders" time="2 days ago" />
              </div>
            </div>
          </div>
        </main>
      </div>
    </div>
  )
}

function StatCard({ title, value, color }: { title: string; value: string; color: string }) {
  const colorClasses = {
    blue: 'bg-blue-50 text-blue-700',
    green: 'bg-green-50 text-green-700',
    yellow: 'bg-yellow-50 text-yellow-700',
    red: 'bg-red-50 text-red-700',
  }

  return (
    <div className={`p-6 rounded-lg ${colorClasses[color as keyof typeof colorClasses]}`}>
      <p className="text-sm font-medium opacity-75">{title}</p>
      <p className="text-3xl font-bold">{value}</p>
    </div>
  )
}

function QuickActionButton({ icon, label }: { icon: string; label: string }) {
  return (
    <Button variant="outline" className="flex flex-col items-center justify-center h-24">
      <span className="text-2xl mb-2">{icon}</span>
      <span className="text-xs">{label}</span>
    </Button>
  )
}

function ActivityItem({ title, description, time }: { title: string; description: string; time: string }) {
  return (
    <div className="flex items-start justify-between p-3 hover:bg-gray-50 rounded">
      <div>
        <p className="font-semibold text-gray-900">{title}</p>
        <p className="text-sm text-gray-600">{description}</p>
      </div>
      <p className="text-xs text-gray-500">{time}</p>
    </div>
  )
}