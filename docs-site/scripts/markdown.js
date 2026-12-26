// Shared by the preview server, Astro development server and NGINX njs
function quality(accept, wanted) {
  let specificity = -1;
  let best = 0;
  const entries = accept.toLowerCase().split(",");
  // The NGINX JavaScript runtime supports indexed loops
  for (let i = 0; i < entries.length; i++) {
    const entry = entries[i];
    const parts = entry.split(";");
    const media = parts.shift().trim();
    const rank = media === wanted ? 2 : media === "text/*" ? 1 : media === "*/*" ? 0 : -1;
    if (rank < 0 || rank < specificity) {
      continue;
    }
    let weight = 1;
    for (let j = 0; j < parts.length; j++) {
      const part = parts[j];
      const match = /^\s*q\s*=\s*(.*)$/i.exec(part);
      if (match) {
        weight = Number(match[1]);
        break;
      }
    }
    if (!Number.isFinite(weight) || weight < 0 || weight > 1) {
      continue;
    }
    if (rank > specificity || weight > best) {
      best = weight;
      specificity = rank;
    }
  }
  return best;
}

/** Prefer HTML for ambiguous requests and leave assets and explicit file names alone */
function target(path, accept) {
  if (!accept || !/text\/markdown/i.test(accept) || !/^\/(?:[\w-]+\/)*[\w-]*$/.test(path)) {
    return "";
  }
  if (quality(accept, "text/markdown") <= quality(accept, "text/html")) {
    return "";
  }
  return (path === "/" ? "/index" : path.replace(/\/$/, "")) + ".md";
}

function nginx(request) {
  return target(request.uri, request.headersIn.Accept);
}

export default { target: target, nginx: nginx };
