import './globals.css'
import type { Metadata } from 'next'

export const metadata: Metadata = {
  title: 'Uçarlar Kuruyemiş E-Ticaret',
  description: 'Taze, yöresel Malatya kayısısı ve kuruyemişleri',
}

export default function RootLayout({
  children,
}: {
  children: React.ReactNode
}) {
  return (
    <html lang="tr">
      <body>{children}</body>
    </html>
  )
}
