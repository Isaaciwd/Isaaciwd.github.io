import { defineCollection } from 'astro:content';
import { glob } from 'astro/loaders';
import { z } from 'zod';

const publications = defineCollection({
    loader: glob({ pattern: "**/*.md", base: "./src/content/publications" }),
    schema: z.object({
        title: z.string(),
        author: z.string().optional(),
        date: z.string().optional(),
        journal: z.string().optional(),
        external_url: z.string().optional(),
        image: z.string().optional(),
        video: z.string().optional(),            // looping muted MP4 thumbnail; image is its poster
        image_credit: z.string().optional(),     // attribution for third-party (e.g. CC BY) figures
        description: z.string().optional(),
        tags: z.array(z.string()).optional(),
        // Additions for the single-page publication list
        year: z.number().optional(),             // sort key; in-prep papers have none and sort first
        venue_short: z.string().optional(),      // label on the thumbnail tile when there is no image
        citation: z.string().optional(),         // volume(issue), article/page numbers
        doi: z.string().optional(),
        status: z.string().optional(),           // e.g. "In preparation"
        first_author: z.boolean().optional(),
        project: z.string().optional(),          // id of the related research project, if any
    }),
});

const talks = defineCollection({
    loader: glob({ pattern: "**/*.md", base: "./src/content/talks" }),
    schema: z.object({
        title: z.string(),
        date: z.string().optional(),
        event: z.string().optional(),
        external_url: z.string().optional(),
        description: z.string().optional(),
        tags: z.array(z.string()).optional(),
        image: z.string().optional(),
    }),
});

const posts = defineCollection({
    loader: glob({ pattern: "**/*.md", base: "./src/content/posts" }),
    schema: z.object({
        title: z.string(),
        date: z.string().optional(),
        description: z.string().optional(),
        author: z.string().optional(),
        tags: z.array(z.string()).optional(),
        external_url: z.string().optional(),
        image: z.string().optional(),
    }),
});

const teaching = defineCollection({
    loader: glob({ pattern: "**/*.md", base: "./src/content/teaching" }),
    schema: z.object({
        title: z.string(),
        institution: z.string().optional(),
        description: z.string().optional(),
        tags: z.array(z.string()).optional(),
        external_url: z.string().url().optional(),
    }),
});

const bio = defineCollection({
    loader: glob({ pattern: "bio.md", base: "./src/content" }),
    schema: z.object({
        name: z.string(),
        avatar: z.string(),
        shortBio: z.string().optional(),
        institution: z.string().optional(),
    }),
});

const projects = defineCollection({
    loader: glob({ pattern: "**/*.md", base: "./src/content/projects" }),
    schema: z.object({
        title: z.string(),
        description: z.string().optional(),
        tags: z.array(z.string()).optional(),
        external_url: z.string().optional(),
        image: z.string().optional(),
        // Additions for the research cards and project pages
        order: z.number().optional(),          // display order (ascending)
        featured: z.boolean().optional(),      // show on the homepage
        headline: z.string().optional(),       // one-line result on the card
        video: z.string().optional(),          // looping muted MP4 (path under public/)
        poster: z.string().optional(),         // still frame; also the reduced-motion fallback
        media_alt: z.string().optional(),
        slides_url: z.string().optional(),
        paper_url: z.string().optional(),
        status: z.string().optional(),         // e.g. "Paper in preparation"
    }),
});

const cv = defineCollection({
    loader: glob({ pattern: "cv.md", base: "./src/content" }),
    schema: z.object({
        name: z.string(),
        title: z.string(),
        experience: z.array(z.object({
            role: z.string(),
            institution: z.string(),
            period: z.string(),
            description: z.string(),
            location: z.string().optional(),
            logo: z.string().optional(),          // path under public/, e.g. /media/logos/ncar.png
            monogram: z.string().optional(),      // tile text when there is no logo
            people_label: z.string().optional(),  // "Advisors", "Host", ...
            people: z.array(z.object({ name: z.string(), url: z.string().optional() })).optional(),
        })).optional(),
        education: z.array(z.object({
            degree: z.string(),
            institution: z.string(),
            period: z.string(),
            thesis: z.string().optional(),
            description: z.string().optional(),
            location: z.string().optional(),
            logo: z.string().optional(),          // path under public/, e.g. /media/logos/ncar.png
            monogram: z.string().optional(),      // tile text when there is no logo
            people_label: z.string().optional(),  // "Advisors", "Host", ...
            people: z.array(z.object({ name: z.string(), url: z.string().optional() })).optional(),
        })).optional(),
    }),
});

export const collections = {
    'publications': publications,
    'talks': talks,
    'posts': posts,
    'bio': bio,
    'projects': projects,
    'cv': cv,
    'teaching': teaching,
};
