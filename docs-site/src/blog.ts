import { getCollection, type CollectionEntry } from "astro:content";

export type Story = CollectionEntry<"docs">;

/** Keep articles, the feed and the homepage in the same order within each publication date */
export async function stories(): Promise<Story[]> {
  const posts = await getCollection("docs", ({ id }) => id.startsWith("blog/"));
  return posts.toSorted(
    (a, b) =>
      (b.data.date ?? "").localeCompare(a.data.date ?? "") ||
      (a.data.order ?? Infinity) - (b.data.order ?? Infinity) ||
      a.id.localeCompare(b.id),
  );
}

export function readingTime(post: Story): string {
  const words = post.body?.trim().split(/\s+/u).length ?? 0;
  return Math.max(1, Math.ceil(words / 225)) + " min read";
}

export function published(date: string): string {
  return Intl.DateTimeFormat("en-GB", {
    day: "numeric",
    month: "short",
    year: "numeric",
    timeZone: "UTC",
  }).format(new Date(date));
}
