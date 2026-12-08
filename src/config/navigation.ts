import type { NavLink } from "../types";

// Single-page site: the first four links jump to sections of the home page.
export const NAV_LINKS: NavLink[] = [
    { href: "/#research", label: "Research", isActive: true },
    { href: "/#publications", label: "Publications", isActive: true },
    { href: "/#experience", label: "Experience", isActive: true },
    { href: "/#talks", label: "Talks", isActive: true },
    { href: "/cv", label: "CV", isActive: true },
];
