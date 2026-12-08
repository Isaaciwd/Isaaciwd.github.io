import type { SocialLink } from "../types";

export const SOCIALS: SocialLink[] = [
    {
        name: "Github",
        href: "https://github.com/Isaaciwd",
        linkTitle: "Isaac Davis on GitHub",
        isActive: true,
    },
    {
        name: "Mail",
        href: "mailto:isaac.davis@colorado.edu",
        linkTitle: "Email Isaac Davis",
        isActive: true,
    },
    {
        name: "Google Scholar",
        href: "https://scholar.google.com/citations?user=h6-FbEkAAAAJ",
        linkTitle: "Isaac Davis on Google Scholar",
        isActive: true,
    },
    {
        name: "ORCID",
        href: "",
        linkTitle: "Isaac Davis on ORCID",
        isActive: false,
    },
    {
        name: "LinkedIn",
        href: "https://www.linkedin.com/in/isaac-d-1b1259a9/",
        linkTitle: "Isaac Davis on LinkedIn",
        isActive: true,
    },
];

export const SOCIAL_ICONS: Record<string, string> = {
    Github: "Github",
    Mail: "Mail",
    Linkedin: "LinkedIn",
    LinkedIn: "LinkedIn",
    "Google Scholar": "GoogleScholar",
    ORCID: "ORCID",
    RSS: "RSS",
};
