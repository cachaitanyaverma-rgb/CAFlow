'use client'

import Link from 'next/link'
import { Button } from '@/components/ui/button'

export default function Home() {
  return (
    <main className="min-h-screen bg-gradient-to-br from-ca-blue to-ca-dark text-white">
      {/* Hero Section */}
      <section className="container mx-auto px-4 py-20">
        <div className="text-center mb-12">
          <h1 className="text-5xl font-bold mb-6">CAFlow</h1>
          <p className="text-xl mb-4">Full-Stack AI-Powered CA Firm Operating System</p>
          <p className="text-lg text-gray-300 mb-8">Transform scattered Excel files, documents, and queries into one structured, review-ready workflow</p>
          
          <div className="flex gap-4 justify-center mb-12">
            <Link href="/auth/login">
              <Button className="bg-white text-ca-blue hover:bg-gray-100 px-8 py-6 text-lg">Login</Button>
            </Link>
            <Link href="/auth/register">
              <Button variant="outline" className="border-white text-white hover:bg-white hover:text-ca-blue px-8 py-6 text-lg">Register</Button>
            </Link>
          </div>
        </div>

        {/* Features Grid */}
        <div className="grid grid-cols-1 md:grid-cols-3 gap-8 mt-20">
          <FeatureCard
            title="Client Management"
            description="Centralized client database with permanent files and engagement history"
          />
          <FeatureCard
            title="Engagement Workflows"
            description="Automated workflows for Audit, GST, Tax, ROC, Payroll and more"
          />
          <FeatureCard
            title="AI Agents"
            description="Intelligent automation for LR generation, document analysis, and ledger audits"
          />
          <FeatureCard
            title="Document Management"
            description="Smart document mapping, versioning, and evidence linking"
          />
          <FeatureCard
            title="Query & Review"
            description="Centralized query management and reviewer workflows"
          />
          <FeatureCard
            title="Reports & Analytics"
            description="Comprehensive dashboards and customizable reports"
          />
        </div>
      </section>

      {/* Features Details Section */}
      <section className="bg-white text-ca-dark py-20">
        <div className="container mx-auto px-4">
          <h2 className="text-4xl font-bold mb-12 text-center">Core Modules</h2>
          
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
            {[
              'Dashboard',
              'Clients',
              'Engagements',
              'Documents',
              'Requirements/LR',
              'Tasks',
              'Queries',
              'Reviews',
              'Audit & Assurance',
              'Control Assurance',
              'Tax Module',
              'GST Module',
              'ROC/MCA',
              'Payroll',
              'Notices',
              'AI Workspace',
            ].map((module) => (
              <div key={module} className="p-6 bg-ca-light rounded-lg border border-gray-200">
                <h3 className="font-semibold text-lg mb-2">{module}</h3>
              </div>
            ))}
          </div>
        </div>
      </section>
    </main>
  )
}

function FeatureCard({ title, description }: { title: string; description: string }) {
  return (
    <div className="bg-white bg-opacity-10 backdrop-blur p-6 rounded-lg border border-white border-opacity-20">
      <h3 className="text-xl font-semibold mb-3">{title}</h3>
      <p className="text-gray-200">{description}</p>
    </div>
  )
}