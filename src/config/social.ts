import type { SocialLink } from "../types";

// TODO(Isaac): fill in Scholar / ORCID / LinkedIn URLs and set isActive: true.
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
        href: "",
        linkTitle: "Isaac Davis on Google Scholar",
        isActive: false,
    },
    {
        name: "ORCID",
        href: "",
        linkTitle: "Isaac Davis on ORCID",
        isActive: false,
    },
    {
        name: "LinkedIn",
        href: "",
        linkTitle: "Isaac Davis on LinkedIn",
        isActive: false,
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
