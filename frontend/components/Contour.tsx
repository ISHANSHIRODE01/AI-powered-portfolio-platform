// A deterministic line drawing shared by the sample and published portfolios.
export function Contour() {
    return <svg aria-hidden="true" viewBox="0 0 600 180" preserveAspectRatio="none"
        className="absolute inset-0 h-full w-full bg-[#1a251f] text-primary">
        {Array.from({length: 45}, (_, i) => {
            const y = i * 4;
            return <path key={i} fill="none" stroke="currentColor" strokeWidth="1"
                opacity={0.32 + i / 85}
                d={`M-10 ${y+45} C140 ${y-120} 205 ${245-y/2} 355 ${90+y/2} S500 ${y-125} 615 ${y+15}`} />;
        })}
    </svg>;
}
