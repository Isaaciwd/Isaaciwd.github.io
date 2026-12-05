import type { PagesConfig } from "../types";

export const PAGES: PagesConfig = {
    home: {
        title: "About",
        subtitle: "",
        isActive: true,
    },
    blog: {
        title: "Blog",
        subtitle: "",
        isActive: false,
    },
    publications: {
        title: "Publications",
        subtitle: "Peer-reviewed papers and work in preparation.",
        isActive: true,
    },
    talks: {
        title: "Talks & Slides",
        subtitle: "Talks, posters, and slide decks.",
        isActive: true,
    },
    projects: {
        title: "Research",
        subtitle: "Machine learning for weather and climate.",
        isActive: true,
    },
    teaching: {
        title: "Teaching",
        subtitle: "",
        isActive: false,
    },
    tags: {
        title: "Tags",
        subtitle: "",
        isActive: false,
    },
    // CV stays off until the resume is finalized and the Apple wording is approved.
    cv: {
        title: "Curriculum Vitae",
        subtitle: "",
        isActive: false,
    },
};
