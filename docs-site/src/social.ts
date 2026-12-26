import { readFileSync } from "node:fs";
import { join } from "node:path";

import { createCanvas, GlobalFonts, loadImage, type SKRSContext2D } from "@napi-rs/canvas";

export type Card = { title: string; description: string; section: string; route: string };

/** Split long generated names at a type boundary when possible, using the actual font metrics */
function wrap(ctx: SKRSContext2D, text: string, width: number, limit: number): string[] {
  const lines: string[] = [];
  let rest = text.trim();
  while (rest && lines.length < limit) {
    if (ctx.measureText(rest).width <= width) {
      lines.push(rest);
      break;
    }
    let left = 1;
    let right = rest.length;
    while (left + 1 < right) {
      const middle = Math.floor((left + right) / 2);
      if (ctx.measureText(rest.slice(0, middle)).width <= width) {
        left = middle;
      } else {
        right = middle;
      }
    }
    let cut = left;
    const preferred = rest.slice(0, left).search(/[\s._/-][^\s._/-]*$/u);
    if (preferred > left * 0.52) {
      cut = preferred + 1;
    }
    if (lines.length === limit - 1) {
      lines.push(rest.slice(0, Math.max(1, cut - 1)).trimEnd() + "…");
      break;
    }
    lines.push(rest.slice(0, cut).trimEnd());
    rest = rest.slice(cut).trimStart();
  }
  return lines;
}

/** Prepaint the common artwork once and reuse each worker's canvas across the reference tree */
export async function cardRenderer(root: string, host: string) {
  const register = (name: string, family: string) => {
    const file = join(
      root,
      "node_modules/@fontsource-variable",
      name,
      "files",
      name + "-latin-wght-normal.woff2",
    );
    if (!GlobalFonts.register(readFileSync(file), family)) {
      throw new Error("Cannot load the social card font " + name);
    }
  };
  register("geist", "GeistMP");
  register("geist-mono", "GeistMonoMP");
  const mark = await loadImage(readFileSync(join(root, "src/assets/brand/logo-dark.svg")));
  const template = createCanvas(1200, 630);
  const c = template.getContext("2d");
  c.fillStyle = "#091b19";
  c.fillRect(0, 0, 1200, 630);
  c.fillStyle = "#35554d";
  for (let x = 805; x < 1200; x += 24) {
    for (let y = 28; y < 630; y += 24) {
      c.fillRect(x, y, 2, 2);
    }
  }
  c.save();
  c.translate(1000, 285);
  c.rotate(-Math.PI / 7);
  for (let i = 3; i >= 0; i--) {
    c.fillStyle = ["#153b34", "#bcf341", "#14483f", "#0c2824"][i]!;
    c.strokeStyle = ["#78c2a8", "#c7f658", "#72b292", "#3e7060"][i]!;
    c.lineWidth = 2;
    c.beginPath();
    c.roundRect(-137 - i * 16, -155 + i * 24, 274, 274, 42);
    c.fill();
    c.stroke();
  }
  c.drawImage(mark, -117, -135, 234, 234);
  c.restore();
  c.drawImage(mark, 57, 43, 64, 64);
  c.font = "700 40px GeistMP";
  c.fillStyle = "#f1f8ec";
  c.fillText("miniproto", 132, 88);
  c.fillStyle = "#35554d";
  c.fillRect(65, 527, 1070, 2);
  c.fillStyle = "#b4d2c8";
  c.font = "500 23px GeistMonoMP";
  c.fillText(host, 65, 583, 360);
  return () => {
    const canvas = createCanvas(1200, 630);
    const ctx = canvas.getContext("2d");
    return async (page: Card) => {
      ctx.drawImage(template, 0, 0);
      ctx.fillStyle = "#c7f75a";
      ctx.font = "500 23px GeistMonoMP";
      ctx.fillText(page.section.toUpperCase(), 66, 171, 710);
      let size = 78;
      let title: string[] = [];
      do {
        ctx.font = "700 " + size + "px GeistMP";
        title = wrap(ctx, page.title, 725, 4);
        if (title.length <= 3 && (title.length < 3 || size <= 62)) {
          break;
        }
        if (size === 46) {
          title = wrap(ctx, page.title, 725, 3);
          break;
        }
        size -= 4;
      } while (size >= 46);
      ctx.fillStyle = "#f2f7ee";
      let y = 199;
      for (const line of title.slice(0, 3)) {
        y += size * 1.04;
        ctx.fillText(line, 62, y, 728);
      }
      ctx.fillStyle = "#bcd0c7";
      ctx.font = "400 28px GeistMP";
      const available = Math.max(1, Math.floor((503 - y - 14) / 37));
      for (const line of wrap(ctx, page.description, 706, Math.min(3, available))) {
        y += 37;
        ctx.fillText(line, 65, y + 14, 710);
      }
      ctx.fillStyle = "#c7f75a";
      ctx.font = "500 22px GeistMonoMP";
      ctx.textAlign = "right";
      const route = page.route.length > 50 ? "…" + page.route.slice(-49) : page.route;
      ctx.fillText(route, 1134, 582, 690);
      ctx.textAlign = "left";
      return canvas.encode("jpeg", 78);
    };
  };
}
