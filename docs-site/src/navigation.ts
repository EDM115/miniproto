type Links = [string, string][];
type Branches = Record<string, Links>;

function validTree(data: unknown): data is Branches {
  return (
    typeof data === "object" &&
    data !== null &&
    Object.values(data).every(
      (list: unknown) =>
        Array.isArray(list) &&
        list.every(
          (row: unknown) =>
            Array.isArray(row) &&
            row.length === 2 &&
            typeof row[0] === "string" &&
            typeof row[1] === "string" &&
            row[1].startsWith("/reference/"),
        ),
    )
  );
}

/** Keep section landing pages and their disclosure buttons independent */
export function enhanceNavigation(pane: HTMLElement, base: string) {
  const current = location.pathname.replace(/\/?$/u, "/");
  const route = () => current.slice(base.length - 1);
  const local = (path: string) => base + path.slice(1);
  const sidebar = document.documentElement.hasAttribute("data-has-sidebar");
  const desktop = matchMedia("(min-width:50rem)");
  const open = new Set<string>();
  const stored = "miniproto-sections:" + base;
  if (sidebar && desktop.matches) {
    try {
      const saved: unknown = JSON.parse(sessionStorage.getItem(stored) ?? "[]");
      if (Array.isArray(saved)) {
        for (const path of saved) {
          if (typeof path === "string") {
            open.add(path);
          }
        }
      }
    } catch {
      /* Storage is optional */
    }
  }
  function reveal() {
    const item =
      pane.querySelector('a[aria-current="page"]') ??
      pane.querySelector('a[aria-current="location"]');
    if (!item || !desktop.matches || !sidebar) {
      return;
    }
    const area = pane.getBoundingClientRect();
    const rect = item.getBoundingClientRect();
    if (rect.top < area.top || rect.bottom > area.bottom) {
      pane.scrollTop += rect.top - area.top - area.height * 0.35;
    }
  }
  function branch(label: string, id: string) {
    const details = document.createElement("details");
    details.dataset.section = id;
    const summary = document.createElement("summary");
    summary.setAttribute("aria-label", "Browse " + label);
    const caret = pane.querySelector("summary svg");
    if (caret) {
      summary.append(caret.cloneNode(true));
    }
    details.append(summary);
    return details;
  }
  function children(entries: Links, groups: Branches, parent: string): HTMLUListElement {
    const list = document.createElement("ul");
    if (entries.length > 90) {
      const buckets = Map.groupBy(entries, ([label]) => label[0].toUpperCase());
      if (buckets.size > 1) {
        for (const [letter, rows] of buckets) {
          const item = document.createElement("li");
          item.className = "alphabet";
          const key = parent + "#" + letter;
          const label = letter + " · " + rows.length;
          const fold = branch(label, key);
          fold.querySelector("summary")!.prepend(label);
          initialize(
            fold,
            rows.some(([, path]) => route().startsWith(path)),
            () => children(rows, groups, parent),
          );
          item.append(fold);
          list.append(item);
        }
        return list;
      }
    }
    for (const [label, path] of entries) {
      const item = document.createElement("li");
      const link = document.createElement("a");
      const text = document.createElement("span");
      // Prefer breaks between words in long Python and Telegram names
      for (const word of label.split(/(?<=[_.])|(?<=[a-z\d])(?=[A-Z])/u)) {
        if (text.hasChildNodes()) {
          text.append(document.createElement("wbr"));
        }
        text.append(word);
      }
      link.append(text);
      const href = local(path);
      link.href = href;
      if (href === current) {
        pane.querySelector('a[aria-current="location"]')?.removeAttribute("aria-current");
        link.setAttribute("aria-current", "page");
      }
      item.append(link);
      if (groups[path]) {
        item.className = "branch";
        const fold = branch(label, href);
        initialize(fold, current.startsWith(href), () => children(groups[path], groups, path));
        item.append(fold);
      }
      list.append(item);
    }
    return list;
  }
  let tree: Promise<Branches> | undefined;
  async function load(details: HTMLDetailsElement) {
    const path = details.dataset.section!.slice(base.length - 1);
    tree ??= fetch(base + "reference/navigation.json").then(async (res) => {
      if (!res.ok) {
        throw new Error(res.statusText);
      }
      const data: unknown = await res.json();
      if (!validTree(data)) {
        throw new Error("Invalid reference navigation");
      }
      return data;
    });
    try {
      const groups = await tree;
      const links = groups[path];
      if (links) {
        details.append(children(links, groups, path));
      }
      requestAnimationFrame(reveal);
    } catch {
      tree = undefined;
      const message = document.createElement("p");
      message.textContent = "Open the section link to browse this index.";
      details.append(message);
      details.addEventListener(
        "toggle",
        () => {
          if (!details.open) {
            message.remove();
            details.addEventListener(
              "toggle",
              () => {
                void load(details);
              },
              { once: true },
            );
          }
        },
        { once: true },
      );
    }
  }
  function initialize(details: HTMLDetailsElement, active: boolean, make?: () => HTMLElement) {
    const key = details.dataset.section!;
    let filled = false;
    const fill = () => {
      if (filled || !details.open) {
        return;
      }
      filled = true;
      if (make) {
        details.append(make());
      } else if (details.hasAttribute("data-reference")) {
        void load(details);
      }
    };
    details.open = active || open.has(key);
    fill();
    details.addEventListener("toggle", () => {
      fill();
      if (!desktop.matches || !sidebar) {
        return;
      }
      if (details.open) {
        open.add(key);
      } else {
        open.delete(key);
      }
      try {
        sessionStorage.setItem(stored, JSON.stringify([...open]));
      } catch {
        /* Keep the native disclosure usable */
      }
    });
  }
  for (const fold of pane.querySelectorAll<HTMLDetailsElement>("details[data-section]")) {
    initialize(fold, fold.open);
  }
  requestAnimationFrame(reveal);
}
