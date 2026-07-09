import type { Metadata } from 'next'

export const metadata: Metadata = {
  title: 'Dashboard - CAFlow',
  description: 'CAFlow Dashboard',
}

export default function DashboardLayout({
  children,
}: {
  children: React.ReactNode
}) {
  return <>{children}</>
}