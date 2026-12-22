import Link from "next/link";

export function Footer() {
    return <footer className="border-t">
        <div className="page-shell flex items-center justify-between gap-4 py-8 text-sm text-muted-foreground">
            <Link href="/">AI Portfolio &copy; {new Date().getFullYear()}</Link>
            <Link href="/signup" className="hover:text-primary">Create a portfolio</Link>
        </div>
    </footer>;
}
