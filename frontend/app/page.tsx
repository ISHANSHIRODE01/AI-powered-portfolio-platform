import Link from "next/link";
import { ArrowRight, ArrowUpRight, FolderGit2, Layers, MessagesSquare, Play } from "lucide-react";
import { Contour } from "@/components/Contour";

const steps = [
    { icon: FolderGit2, title: "Choose your work", text: "Import a public GitHub repository or add a project by hand." },
    { icon: Layers, title: "Describe your role", text: "List your skills and use AI to refine your project descriptions." },
    { icon: MessagesSquare, title: "Share one link", text: "Visitors can explore your projects, ask questions and download your resume." },
];

export default function Home() {
    return <div className="mx-auto w-full max-w-7xl px-6 md:px-12">
        <section className="grid items-center gap-14 py-14 md:py-24 lg:grid-cols-[1.1fr_1fr]">
            <div>
                <p className="eyebrow flex items-center gap-3"><span className="h-px w-8 bg-primary" /> Developer portfolios</p>
                <h1 className="my-7 text-[clamp(3.2rem,6.15vw,5.8rem)] leading-[1.01] tracking-[-.065em] font-semibold">
                    Show what<br/>you <span className="text-primary">built.</span>
                </h1>
                <p className="max-w-md text-lg leading-relaxed text-muted-foreground">Turn your repositories into a portfolio with project stories, a downloadable resume and an AI assistant that answers questions about your work.</p>
                <div className="mt-9 flex flex-wrap gap-3">
                    <Link href="/signup" className="action">Build my portfolio <ArrowRight size={17}/></Link>
                    <Link href="/demo" className="action secondary"><Play size={14}/> Try Demo</Link>
                </div>
            </div>
            <aside aria-label="Sample portfolio" className="relative min-w-0 rounded-3xl border bg-card shadow-2xl">
                <div className="flex items-center justify-between px-6 py-4 text-xs text-muted-foreground">
                    <span className="font-mono">/maya</span> Sample portfolio
                </div>
                <div className="relative h-32 overflow-hidden"><Contour/></div>
                <div className="px-6 pb-3 md:px-8">
                    <div className="relative -mt-9 grid size-20 place-items-center rounded-2xl border-4 border-card bg-primary text-2xl font-bold text-primary-foreground">MR</div>
                    <h2 className="mt-4 text-3xl font-semibold tracking-tight">Maya Rao</h2>
                    <p className="mt-1 mb-6 text-muted-foreground">Backend engineer building tools for ML teams.</p>
                    {["Drift Monitor", "Queue Inspector"].map((name,i) =>
                        <div key={name} className="flex items-center gap-4 border-t py-4">
                            <span className="font-mono text-xs text-primary">0{i+1}</span>
                            <strong className="font-medium">{name}</strong>
                            <span className="ml-auto text-xs text-muted-foreground">{i ? "TypeScript" : "Python"}</span>
                        </div>)}
                    <Link href="/demo" className="flex items-center gap-2 border-t py-4 text-sm text-primary hover:underline">Explore demo workspace <ArrowUpRight size={15}/></Link>
                </div>
            </aside>
        </section>
        <section id="how-it-works" aria-label="How it works" className="grid gap-8 border-t py-12 md:grid-cols-3">
            {steps.map(({icon: Icon,title,text}) => <div key={title}>
                <Icon className="mb-4 text-primary" />
                <h2 className="text-xl font-medium tracking-tight">{title}</h2>
                <p className="mt-2 max-w-xs text-sm leading-6 text-muted-foreground">{text}</p>
            </div>)}
        </section>
    </div>;
}
