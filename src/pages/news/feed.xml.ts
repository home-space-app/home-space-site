// Atom feed of the News page, one entry per day.
import type { APIRoute } from 'astro';
import { newsDays } from '../../data/news';
import { SITE_URL } from '../../data/site';

const x = (s: string) => s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');

export const GET: APIRoute = async () => {
  const days = await newsDays();
  const url = `${SITE_URL}/news/`;
  const updated = days[0]?.id ?? new Date().toISOString().slice(0, 10);
  const entries = days.map(d => `  <entry>
    <title>${x(d.data.title)}</title>
    <id>${url}#${d.id}</id>
    <link href="${url}#${d.id}"/>
    <updated>${d.id}T00:00:00Z</updated>
    <summary>${x(d.data.summary)}</summary>
    <content type="html">${x(d.rendered?.html ?? '')}</content>
  </entry>`).join('\n');
  const body = `<?xml version="1.0" encoding="utf-8"?>
<feed xmlns="http://www.w3.org/2005/Atom">
  <title>Home Space news</title>
  <subtitle>What is new in Home Space, the open-source self-hosted cloud storage: releases and changes, newest first.</subtitle>
  <id>${url}</id>
  <link href="${url}"/>
  <link rel="self" href="${url}feed.xml"/>
  <updated>${updated}T00:00:00Z</updated>
  <author><name>Home Space</name></author>
  <icon>${SITE_URL}/favicon.svg</icon>
${entries}
</feed>
`;
  return new Response(body, { headers: { 'Content-Type': 'application/atom+xml; charset=utf-8' } });
};
