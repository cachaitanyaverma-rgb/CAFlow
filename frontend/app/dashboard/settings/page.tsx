'use client'

import Sidebar from '@/components/layout/sidebar'
import Navbar from '@/components/layout/navbar'
import { Button } from '@/components/ui/button'
import { Input } from '@/components/ui/input'
import { useState } from 'react'

export default function SettingsPage() {
  const [profileData, setProfileData] = useState({
    fullName: 'Chaitanya Verma',
    email: 'chaitanya@caflow.com',
    phone: '+91 9876543210',
    company: 'My CA Firm',
  })

  const handleSaveProfile = () => {
    console.log('Profile saved:', profileData)
  }

  return (
    <div className="flex h-screen bg-gray-100">
      <Sidebar />
      <div className="flex-1 flex flex-col">
        <Navbar />
        <main className="flex-1 overflow-auto">
          <div className="container mx-auto p-8">
            <div className="mb-8">
              <h1 className="text-4xl font-bold text-gray-900 mb-2">Settings</h1>
              <p className="text-gray-600">Manage your account and preferences</p>
            </div>

            {/* Profile Settings */}
            <div className="bg-white rounded-lg shadow p-8 mb-8">
              <h2 className="text-2xl font-bold mb-6">Profile Settings</h2>
              <div className="space-y-6">
                <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
                  <div>
                    <label className="block text-sm font-medium mb-2">Full Name</label>
                    <Input
                      value={profileData.fullName}
                      onChange={(e) => setProfileData({ ...profileData, fullName: e.target.value })}
                    />
                  </div>
                  <div>
                    <label className="block text-sm font-medium mb-2">Email</label>
                    <Input
                      type="email"
                      value={profileData.email}
                      onChange={(e) => setProfileData({ ...profileData, email: e.target.value })}
                    />
                  </div>
                  <div>
                    <label className="block text-sm font-medium mb-2">Phone</label>
                    <Input
                      value={profileData.phone}
                      onChange={(e) => setProfileData({ ...profileData, phone: e.target.value })}
                    />
                  </div>
                  <div>
                    <label className="block text-sm font-medium mb-2">Company</label>
                    <Input
                      value={profileData.company}
                      onChange={(e) => setProfileData({ ...profileData, company: e.target.value })}
                    />
                  </div>
                </div>
                <Button onClick={handleSaveProfile}>Save Changes</Button>
              </div>
            </div>

            {/* System Settings */}
            <div className="bg-white rounded-lg shadow p-8 mb-8">
              <h2 className="text-2xl font-bold mb-6">System Settings</h2>
              <div className="space-y-4">
                <SettingsCheckbox label="Enable email notifications" defaultChecked={true} />
                <SettingsCheckbox label="Enable two-factor authentication" defaultChecked={false} />
                <SettingsCheckbox label="Auto-save documents" defaultChecked={true} />
              </div>
            </div>

            {/* Danger Zone */}
            <div className="bg-white rounded-lg shadow p-8 border-l-4 border-red-500">
              <h2 className="text-2xl font-bold mb-6 text-red-600">Danger Zone</h2>
              <Button variant="destructive">Delete Account</Button>
            </div>
          </div>
        </main>
      </div>
    </div>
  )
}

function SettingsCheckbox({ label, defaultChecked }: { label: string; defaultChecked: boolean }) {
  const [checked, setChecked] = useState(defaultChecked)
  return (
    <label className="flex items-center gap-3 cursor-pointer">
      <input
        type="checkbox"
        checked={checked}
        onChange={(e) => setChecked(e.target.checked)}
        className="w-4 h-4"
      />
      <span>{label}</span>
    </label>
  )
}