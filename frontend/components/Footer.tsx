import Link from "next/link";

export function Footer() {
    return <footer className="border-t">
        <div className="mx-auto flex max-w-7xl items-center justify-between px-6 py-8 text-sm text-muted-foreground md:px-12">
            <Link href="/">AI Portfolio &copy; {new Date().getFullYear()}</Link>
            <Link href="/signup" className="hover:text-primary">Create a portfolio</Link>
        </div>
    </footer>;
}
