export const API_URL = (process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000").replace(/\/+$/, "");

export function saveSession(data: { access_token: string; expires_in: number }) {
    localStorage.setItem("token", data.access_token);
    // Only the API validates credentials. Middleware uses a short-lived presence marker.
    document.cookie = "token=present; path=/; SameSite=Lax; max-age=" + data.expires_in;
}
