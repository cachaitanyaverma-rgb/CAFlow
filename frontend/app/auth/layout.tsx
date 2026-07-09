import type { Metadata } from 'next'

export const metadata: Metadata = {
  title: 'Login - CAFlow',
  description: 'Login to CAFlow',
}

export default function AuthLayout({
  children,
}: {
  children: React.ReactNode
}) {
  return <div>{children}</div>
}