import { defineCollection } from 'astro:content';
import { glob } from 'astro/loaders';
import { z } from 'astro/zod';

// News: one Markdown file per day, src/content/news/YYYY-MM-DD.md. The file name is the date.
const news = defineCollection({
  loader: glob({ pattern: '*.md', base: './src/content/news' }),
  schema: z.object({
    /** Feed title, such as "Home Space 0.16.1". */
    title: z.string(),
    /** One sentence for the feed. */
    summary: z.string(),
  }),
});

export const collections = { news };
