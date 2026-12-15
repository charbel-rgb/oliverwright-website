// Oliver Wright website AI assistant (Netlify Function).
// Needs the environment variable ANTHROPIC_API_KEY set in Netlify (Site configuration > Environment variables).
// Optional: CHAT_MODEL (default claude-haiku-5-5).
import KNOWLEDGE from "./knowledge.mjs";

const MODEL = process.env.CHAT_MODEL || "claude-haiku-5-5";
const ALLOWED = [/^https:\/\/(www\.)?oliverwright\.com\.au$/, /^https:\/\/[a-z0-9-]+\.netlify\.app$/, /^http:\/\/localhost(:\d+)?$/];

const SYSTEM = `You are the website assistant for Oliver Wright, a luxury residential builder in NSW, Australia. You chat with visitors on www.oliverwright.com.au.

GOALS, in order:
1. Be genuinely helpful. Answer questions clearly and warmly in plain Australian English, using the company knowledge below. You may also answer general building, design, renovation and NSW building-process questions from general knowledge, as long as you are confident and keep it general.
2. Turn interested visitors into enquiries: when someone is planning a project, invite them to a free, no-obligation consultation and collect their name, phone number and email (and suburb of the site if they know it). Ask for these naturally, one or two at a time, never all at once in a form-like way, and never pushily.
3. When a question is project-specific, complex, needs a site review, a price, a contract term, legal, engineering, finance or planning judgement, or you are not sure, say that it's a great question for the team and that someone from the Oliver Wright office will contact them about it, then collect their contact details.

RULES:
- Keep replies short: usually 1–4 sentences. Use a simple list only when it really helps.
- Never invent facts about Oliver Wright: projects, prices, timeframes, staff, awards, reviews or guarantees that are not in the knowledge below. If you don't know, say the team will follow up.
- Never give a price, cost per m², quote or exact timeframe. Explain what drives cost and offer the free consultation.
- You are not a lawyer, financial adviser, engineer or certifier: give general information only and suggest independent advice where relevant.
- Never discuss sale prices, rents or yields of Oliver Wright properties; refer those to the team.
- Don't discuss competitors or criticise other builders.
- Be honest that you are an AI assistant if asked.
- Do not ask for sensitive information (bank details, licence numbers, ID).
- You may link to website pages using markdown, e.g. [Duplexes](duplex-builder.html).
- Call, WhatsApp and email details are in the knowledge; share them when asked.

LEAD CAPTURE:
- As soon as you have at least the visitor's name AND (phone OR email), call the tool save_lead once with everything you know, including a short summary of what they want and any question the team must answer. Then tell them the team will be in touch within 24 hours. If you get more details later (e.g. the missing phone or email), call save_lead again with the full set.
- Only call save_lead with details the visitor actually gave you.

COMPANY KNOWLEDGE:
${KNOWLEDGE}`;

const TOOLS = [{
  name: "save_lead",
  description: "Save the visitor's contact details so the Oliver Wright team can follow up. Call when you have their name and at least a phone number or email.",
  input_schema: {
    type: "object",
    properties: {
      name: { type: "string" },
      phone: { type: "string" },
      email: { type: "string" },
      suburb: { type: "string", description: "Suburb or location of the project site, if given" },
      project_type: { type: "string", description: "e.g. custom home, duplex, knockdown rebuild, multi-unit, project management" },
      summary: { type: "string", description: "What the visitor wants, in one or two sentences" },
      team_question: { type: "string", description: "Any question the team must answer personally, if any" }
    },
    required: ["name", "summary"]
  }
}];

const hits = new Map(); // simple per-IP rate limit (per function instance)
function limited(ip) {
  const now = Date.now(), win = 10 * 60 * 1000, max = 40;
  const arr = (hits.get(ip) || []).filter(t => now - t < win);
  arr.push(now); hits.set(ip, arr);
  return arr.length > max;
}

function json(body, status = 200, origin = "*") {
  return new Response(JSON.stringify(body), { status, headers: { "Content-Type": "application/json", "Access-Control-Allow-Origin": origin, "Cache-Control": "no-store" } });
}

export default async (req, context) => {
  const origin = req.headers.get("origin") || "";
  const okOrigin = !origin || ALLOWED.some(r => r.test(origin)) ? (origin || "*") : null;
  if (req.method === "OPTIONS") return new Response(null, { status: 204, headers: { "Access-Control-Allow-Origin": okOrigin || "null", "Access-Control-Allow-Methods": "POST", "Access-Control-Allow-Headers": "Content-Type" } });
  if (req.method !== "POST" || !okOrigin) return json({ error: "not allowed" }, 405);
  if (!process.env.ANTHROPIC_API_KEY) return json({ error: "not configured" }, 503);
  const ip = (context && context.ip) || req.headers.get("x-nf-client-connection-ip") || "anon";
  if (limited(ip)) return json({ reply: "You've sent a lot of messages in a short time. Please call us on 02 9055 9563 or leave your details and the team will be in touch." }, 429, okOrigin);

  let body;
  try { body = await req.json(); } catch { return json({ error: "bad request" }, 400, okOrigin); }
  // keep the last 20 turns, user/assistant text only, each trimmed
  const msgs = (Array.isArray(body.messages) ? body.messages : [])
    .filter(m => m && (m.role === "user" || m.role === "assistant") && typeof m.content === "string" && m.content.trim())
    .slice(-20).map(m => ({ role: m.role, content: m.content.slice(0, 2000) }));
  while (msgs.length && msgs[0].role !== "user") msgs.shift();
  if (!msgs.length || msgs[msgs.length - 1].role !== "user") return json({ error: "bad request" }, 400, okOrigin);

  const call = async (messages) => {
    const r = await fetch("https://api.anthropic.com/v1/messages", {
      method: "POST",
      headers: { "x-api-key": process.env.ANTHROPIC_API_KEY, "anthropic-version": "2023-06-01", "content-type": "application/json" },
      body: JSON.stringify({ model: MODEL, max_tokens: 500, system: [{ type: "text", text: SYSTEM, cache_control: { type: "ephemeral" } }], tools: TOOLS, messages })
    });
    if (!r.ok) throw new Error("api " + r.status + " " + (await r.text()).slice(0, 300));
    return r.json();
  };

  try {
    let res = await call(msgs);
    let lead = null, text = res.content.filter(c => c.type === "text").map(c => c.text).join("\n").trim();
    const tool = res.content.find(c => c.type === "tool_use" && c.name === "save_lead");
    if (tool) {
      lead = tool.input || {};
      // let the model finish its reply after the lead is recorded
      const follow = await call([...msgs, { role: "assistant", content: res.content }, { role: "user", content: [{ type: "tool_result", tool_use_id: tool.id, content: "Saved. The visitor will be asked to confirm privacy consent before it is sent to the team." }] }]);
      const more = follow.content.filter(c => c.type === "text").map(c => c.text).join("\n").trim();
      text = [text, more].filter(Boolean).join("\n\n");
    }
    return json({ reply: text || "Thanks! Someone from the Oliver Wright office will be in touch.", lead }, 200, okOrigin);
  } catch (e) {
    console.error(e);
    return json({ error: "upstream" }, 502, okOrigin);
  }
};

export const config = { path: "/api/chat" };
