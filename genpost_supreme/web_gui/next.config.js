/** @type {import('next').NextConfig} */
const nextConfig = {
  reactStrictMode: true,
  swcMinify: true,
  images: {
    domains: ['localhost', 'genpost.local'],
    unoptimized: process.env.NODE_ENV === 'development',
  },
  experimental: {
    appDir: true,
  },
  env: {
    GENPOST_API_URL: process.env.GENPOST_API_URL || 'http://localhost:8000',
    GENPOST_WS_URL: process.env.GENPOST_WS_URL || 'ws://localhost:8000',
  },
  // PWA Configuration
  pwa: {
    dest: 'public',
    register: true,
    skipWaiting: true,
  },
  // Security Headers
  async headers() {
    return [
      {
        source: '/:path*',
        headers: [
          {
            key: 'X-DNS-Prefetch-Control',
            value: 'on',
          },
          {
            key: 'Strict-Transport-Security',
            value: 'max-age=63072000; includeSubDomains; preload',
          },
          {
            key: 'X-XSS-Protection',
            value: '1; mode=block',
          },
          {
            key: 'X-Frame-Options',
            value: 'SAMEORIGIN',
          },
          {
            key: 'X-Content-Type-Options',
            value: 'nosniff',
          },
          {
            key: 'Referrer-Policy',
            value: 'strict-origin-when-cross-origin',
          },
        ],
      },
    ];
  },
};

module.exports = nextConfig;
