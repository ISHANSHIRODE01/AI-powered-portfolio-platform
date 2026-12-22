"use client";

import { API_URL } from "@/lib/api";

import { useEffect, useState } from "react";
import { useParams } from "next/navigation";
import { Contour } from "@/components/Contour";
import { Download, MessageSquare, ArrowUpRight } from "lucide-react";
import Link from "next/link";

interface Skill {
    id: number;
    name: string;
    level: string;
}

interface Project {
    id: number;
    title: string;
    description: string;
    github_url?: string;
    demo_url?: string;
    tech_stack: string[];
}

interface Profile {
    user_id: number;
    full_name: string;
    bio: string;
    skills: Skill[];
    projects: Project[];
}

export default function PublicProfile() {
    const params = useParams();
    const username = params.username as string;

    return <Portfolio key={username} username={username} />;
}

function Portfolio({ username }: { username: string }) {
    const [profile, setProfile] = useState<Profile | null>(null);
    const [error, setError] = useState("");
    const handle = encodeURIComponent(username);

    useEffect(() => {
        const controller = new AbortController();
        fetch(`${API_URL}/portfolio/${handle}/public`, { signal: controller.signal })
            .then(async response => {
                if (response.status === 404) return setError("Portfolio not found");
                if (!response.ok) throw new Error();
                setProfile(await response.json());
            })
            .catch(() => {
                if (!controller.signal.aborted) setError("Could not load this portfolio");
            });
        return () => controller.abort();
    }, [handle]);

    if (error) return <section className="m-auto p-10 text-center">
        <h1 className="mb-6 text-3xl">{error}</h1>
        <button className="action" onClick={() => location.reload()}>Try again</button>
        <Link className="ml-6 underline" href="/">Go home</Link>
    </section>;
    if (!profile) return <div role="status" className="mx-auto my-16 w-5/6 max-w-5xl animate-pulse">
        <span className="sr-only">Loading portfolio</span>
        <div className="h-60 rounded-3xl bg-card"/><div className="mt-8 h-12 w-1/2 rounded-lg bg-card"/>
    </div>;

    const name = profile.full_name || username;
    const initials = name.trim().split(/\s+/).slice(0,2).map(word => word[0]).join("").toUpperCase();
    return <article className="mx-auto w-full max-w-5xl px-5 py-8 [overflow-wrap:anywhere] md:py-14">
        <div className="relative h-36 overflow-hidden rounded-3xl md:h-52"><Contour/></div>
        <div className="relative ml-6 -mt-12 grid size-24 place-items-center rounded-3xl border-4 border-background bg-primary text-3xl font-semibold text-primary-foreground">{initials}</div>
        <header className="flex flex-wrap items-center justify-between gap-6 border-b py-8">
            <div className="max-w-lg">
                <h1 className="text-4xl font-semibold tracking-tight sm:text-5xl">{name}</h1>
                {profile.bio && <p className="mt-3 text-lg text-muted-foreground">{profile.bio}</p>}
            </div>
            <div className="flex flex-wrap gap-3">
                <Link className="action" href={`/chat?user=${handle}`}><MessageSquare size={17}/> Ask AI Assistant</Link>
                <a className="action secondary" href={`${API_URL}/portfolio/${handle}/resume`} download><Download size={17}/> Download resume</a>
            </div>
        </header>
        <div className="grid gap-10 py-10 md:grid-cols-[1fr_2.4fr]">
            <section><h2 className="eyebrow mb-5">Skills</h2>
                {profile.skills.map(s => <div key={s.id} className="flex justify-between gap-2 border-b py-3">
                    {s.name}<span className="text-sm text-muted-foreground">{s.level}</span>
                </div>)}
                {!profile.skills.length && <p className="text-muted-foreground">No skills listed yet.</p>}
            </section>
            <section><h2 className="eyebrow mb-5">Projects / {profile.projects.length}</h2>
                {!profile.projects.length && <p className="text-muted-foreground">No projects published yet.</p>}
                {profile.projects.map(project => <article key={project.id} className="mb-5 rounded-2xl border bg-card p-6">
                    <h3 className="text-2xl font-semibold tracking-tight">{project.title}</h3>
                    <p className="my-4 whitespace-pre-line leading-relaxed text-muted-foreground">{project.description}</p>
                    <div className="flex flex-wrap gap-2">{project.tech_stack.map((tech,i) =>
                        <span key={i} className="rounded-lg border px-3 py-1 text-xs">{tech}</span>)}</div>
                    {[project.github_url, project.demo_url].map((url,i) => url && /^https?:\/\//i.test(url) &&
                        <a key={i} href={url} target="_blank" rel="noopener noreferrer" className="mt-5 mr-5 inline-flex items-center gap-1 text-sm text-primary hover:underline">
                            {i ? "Live demo" : "Repository"} <ArrowUpRight size={15}/>
                        </a>)}
                </article>)}
            </section>
        </div>
    </article>;
}
