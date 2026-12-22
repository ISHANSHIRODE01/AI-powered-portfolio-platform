"use client";

import { API_URL, saveSession } from "@/lib/api";

import { useEffect, useRef } from "react";
import { useRouter } from "next/navigation";
import { Loader2 } from "lucide-react";

export default function DemoPage() {
    const router = useRouter();

    const started = useRef(false);
    useEffect(() => {
        if (started.current) return;
        started.current = true;
        const initDemo = async () => {
            try {
                const res = await fetch(`${API_URL}/auth/demo`, { method: "POST" });
                if (res.ok) {
                    const data = await res.json();
                    saveSession(data);
                    router.replace("/dashboard");
                } else {
                    router.replace("/login");
                }
            } catch {
                router.replace("/login");
            }
        };
        initDemo();
    }, [router]);

    return (
        <div className="min-h-screen flex items-center justify-center">
            <div className="text-center space-y-4">
                <Loader2 className="h-12 w-12 animate-spin text-primary mx-auto" />
                <p className="text-lg text-muted-foreground">Setting up demo account...</p>
            </div>
        </div>
    );
}
