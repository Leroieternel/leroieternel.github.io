const panels = [...document.querySelectorAll(".request-card")];
const robotMethods = /\br\.(?:spec|get_obs|submit|hold|finish|fk|ik|status|wait_ready)\([^\n)]*\)/gi;
const outputRules = /Respond with exactly one tool call per turn\.|Reply with exactly one tool call from the provided tools\.|\bmove_eef\b|\b(?:joint_position|ee_pose)\b|\b(?:POST \/finish|\/app\/output\/(?:trajectory\.npz|gen\.py|solution\/solve\.py))\b/gi;
const formatFields = new Set(["required", "strict", "additionalProperties", "tool_choice", "parallel_tool_calls", "response_format"]);
const actionTool = /(?:^|__)(?:spec|observe|submit|kinematics|finish|move_eef|give_up)$/;

function element(tag, css, text) {
  const item = document.createElement(tag);
  if (css) item.className = css;
  if (text !== undefined) item.textContent = text;
  return item;
}

function directText(message) {
  if (typeof message.content === "string") return message.content;
  if (!Array.isArray(message.content)) return "";
  return message.content.map(part => typeof part === "string" ? part : part.text || "").join("\n");
}

function kindOf(key, value, inside) {
  if (!inside && (key === "tools" || key === "functions")) return "tools";
  if (!inside && (key === "instructions" || key === "system")) return "system";
  if (value && typeof value === "object" && !Array.isArray(value)) {
    if (["developer", "system"].includes(value.role)) return "system";
    if (value.type === "input_text" && /^<(?:environment_context|permissions instructions)>/.test(value.text || "")) return "context";
    if (value.role === "user") {
      const text = directText(value);
      if (!/## Task\b/i.test(text) && /^(?:<environment_context>|# AGENTS\.md instructions)/i.test(text)) return "context";
      if (/World-frame grasp-point state|Env steps remaining before the episode ends|^Instruction:/im.test(text)
          && !/TASK RECIPE:/.test(text)) return "observation";
      return "task";
    }
    if (value.role === "tool" || value.type === "function_call_output") return "observation";
    if (!inside && ["image", "image_url", "input_image"].includes(value.type)) return "observation";
  }
  return "";
}

function appendHighlighted(parent, value, card) {
  const matches = [...value.matchAll(robotMethods), ...value.matchAll(outputRules)];
  matches.sort((a, b) => a.index - b.index || b[0].length - a[0].length);
  let cursor = 0;
  for (const match of matches) {
    if (match.index < cursor) continue;
    parent.append(value.slice(cursor, match.index));
    const mark = element("mark", "contract-text", match[0]);
    if ((card === "efe" && /^r\.spec\(/.test(match[0])) ||
        (card === "robodojo" && /^Respond with exactly one/.test(match[0]))) {
      mark.dataset.primary = "true";
    }
    parent.append(mark);
    cursor = match.index + match[0].length;
  }
  parent.append(value.slice(cursor));
}

function newLine(parent, depth) {
  const line = element("div", "line");
  line.style.setProperty("--inset", Math.min(depth, 6) * 0.48 + "rem");
  parent.append(line);
  return line;
}

function keyAndColon(line, key, inside) {
  if (key === null) return;
  const highlight = formatFields.has(key) || (inside === "tools" && ["targets", "note"].includes(key));
  line.append(element("span", highlight ? "key contract-key" : "key", JSON.stringify(key)));
  line.append(element("span", "syntax", ": "));
}

function imageField(parent, key, value, container, depth, ending) {
  const isDataUrl = value.startsWith("data:image/");
  const isImageBytes = key === "data" && /^image\//.test(container?.media_type || "");
  if (!isDataUrl && !isImageBytes) return false;
  const url = isDataUrl ? value : "data:" + container.media_type + ";base64," + value;
  const field = element("div", "image-field");
  field.style.setProperty("--inset", Math.min(depth, 6) * 0.48 + "rem");
  const line = newLine(field, 0);
  keyAndColon(line, key, "observation");
  const img = element("img");
  img.alt = "Camera image in the model request";
  img.src = url;
  img.loading = "lazy";
  field.append(img);
  const details = element("details");
  const label = isDataUrl ? url.slice(0, url.indexOf(",") + 1) : container.media_type + " · base64";
  details.append(element("summary", "", label));
  details.addEventListener("toggle", () => {
    if (details.open && !details.querySelector("code")) details.append(element("code", "", JSON.stringify(value)));
  });
  field.append(details);
  if (ending) field.append(element("span", "syntax", ending));
  parent.append(field);
  return true;
}

function renderValue(parent, key, value, depth, ending, inside, container, card) {
  const kind = kindOf(key, value, inside);
  const effectiveKind = kind || inside;
  const node = element("div", "node");
  if (kind && kind !== inside) {
    node.classList.add("region");
    node.dataset.kind = kind;
  }
  if (effectiveKind === "tools" && value && typeof value.name === "string" && actionTool.test(value.name)) {
    node.classList.add("robot-tool");
    if (value.name === "move_eef" || /__submit$/.test(value.name)) node.dataset.actionSchema = "true";
  }
  const name = container?.name ?? container?.function?.name;
  if (inside === "tools" && (key === "required" || (key === "parameters" && name === "move_eef"))) {
    node.classList.add("contract-group");
  }
  parent.append(node);
  if (typeof value === "string" && imageField(node, key, value, container, depth, ending)) return;
  const line = newLine(node, depth);
  keyAndColon(line, key, effectiveKind);
  if (value !== null && typeof value === "object") {
    const isArray = Array.isArray(value);
    const entries = Object.entries(value);
    const open = isArray ? "[" : "{";
    const close = isArray ? "]" : "}";
    line.append(element("span", "syntax", open));
    if (!entries.length) {
      line.append(element("span", "syntax", close + ending));
      return;
    }
    entries.forEach(([childKey, childValue], index) => {
      renderValue(node, isArray ? null : childKey, childValue, depth + 1,
        index + 1 < entries.length ? "," : "", effectiveKind, value, card);
    });
    newLine(node, depth).append(element("span", "syntax", close + ending));
    return;
  }
  if (typeof value === "string") {
    line.append(element("span", "syntax", '"'));
    const literal = element("span", "string");
    if (effectiveKind === "tools" && key === "name" && actionTool.test(value)) {
      literal.append(element("mark", "contract-text", value));
    } else {
      appendHighlighted(literal, value, card);
    }
    line.append(literal, element("span", "syntax", '"'));
  } else {
    line.append(element("span", "literal", JSON.stringify(value)));
  }
  if (ending) line.append(element("span", "syntax", ending));
}

async function getJSON(url) {
  const response = await fetch(url);
  if (!response.ok) throw new Error(String(response.status));
  return response.json();
}

async function readPanel(panel) {
  const doc = panel.querySelector(".document");
  doc.setAttribute("aria-busy", "true");
  try {
    const value = await getJSON(panel.querySelector(".json-link").href);
    const fragment = document.createDocumentFragment();
    renderValue(fragment, null, value, 0, "", "", null, panel.id);
    doc.replaceChildren(fragment);
  } catch {
    doc.textContent = "The request could not be opened. Use the JSON link above.";
  } finally {
    doc.setAttribute("aria-busy", "false");
  }
}

function jump(doc, kind) {
  let target = doc.querySelector('[data-kind="' + kind + '"]');
  if (kind === "tools") target = doc.querySelector("[data-action-schema]") || target;
  if (kind === "contract") {
    target = doc.querySelector("[data-primary]") || doc.querySelector(".contract-text, .contract-group, .contract-key");
  }
  if (target) doc.scrollTop += target.getBoundingClientRect().top - doc.getBoundingClientRect().top -
    (kind === "contract" ? 54 : 14);
  return Boolean(target);
}

for (const button of document.querySelectorAll("[data-jump]")) {
  button.addEventListener("click", () => {
    const reached = panels.filter(panel => jump(panel.querySelector(".document"), button.dataset.jump));
    history.replaceState(null, "", "#" + button.dataset.jump);
    document.getElementById("status").textContent = button.textContent + " · " +
      reached.map(panel => panel.querySelector("h2").textContent).join(", ");
  });
}

const track = document.getElementById("comparison");
const columnButtons = [...document.querySelectorAll("[data-column]")];
for (const button of columnButtons) {
  button.addEventListener("click", () => {
    const panel = document.getElementById(button.dataset.column);
    track.scrollLeft += panel.getBoundingClientRect().left - track.getBoundingClientRect().left;
  });
}
function selectColumn() {
  const active = track.scrollLeft > track.clientWidth / 2 ? "robodojo" : "efe";
  for (const button of columnButtons) button.setAttribute("aria-pressed", String(button.dataset.column === active));
}
track.addEventListener("scroll", selectColumn, {passive: true});
selectColumn();
getJSON("sources.json").then(sources => {
  for (const panel of panels) panel.querySelector(".profile").textContent = sources[panel.id].profile;
}).catch(() => {});
await Promise.all(panels.map(readPanel));
if (["system", "task", "tools", "observation", "contract"].includes(location.hash.slice(1))) {
  for (const panel of panels) jump(panel.querySelector(".document"), location.hash.slice(1));
}
