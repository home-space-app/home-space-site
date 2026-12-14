import { getCollection, render } from 'astro:content';

/** News days, newest first. The entry id is the file name: the date, YYYY-MM-DD. */
export async function newsDays() {
  const days = await getCollection('news');
  for (const d of days) {
    if (!/^\d{4}-\d{2}-\d{2}$/.test(d.id)) throw new Error(`news file must be named YYYY-MM-DD.md: ${d.id}`);
  }
  return days.sort((a, b) => b.id.localeCompare(a.id));
}

export { render };

export function longDate(iso: string) {
  return new Date(`${iso}T00:00:00Z`).toLocaleDateString('en-GB', { day: 'numeric', month: 'long', year: 'numeric', timeZone: 'UTC' });
}
