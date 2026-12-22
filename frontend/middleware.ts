import { NextResponse } from 'next/server'
import type { NextRequest } from 'next/server'

export function middleware(request: NextRequest) {
    const token = request.cookies.get('token')?.value

    const protectedRoutes = ['/dashboard', '/chat', '/ai-enhancer', '/github']
    const isProtected = protectedRoutes.some(route => request.nextUrl.pathname.startsWith(route))

    if (request.nextUrl.pathname === '/chat' && request.nextUrl.searchParams.get('user')?.trim()) {
        return NextResponse.next()
    }

    if (isProtected) {
        if (!token) {
            return NextResponse.redirect(new URL('/login', request.url))
        }
    }

    return NextResponse.next()
}

export const config = {
    matcher: ['/dashboard/:path*', '/chat/:path*', '/ai-enhancer/:path*', '/github/:path*'],
}
