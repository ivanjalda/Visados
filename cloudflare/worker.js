/**
 * VisaGlobo — servidor gratuito en Cloudflare Workers (bot personal de Telegram + altas + soporte).
 *
 * Datos de usuarios SOLO en Cloudflare KV (privado). Nunca en el repositorio público.
 *
 * Configuración (Cloudflare → Workers → visaglobo-bot → Settings):
 *   KV namespace binding:  USERS
 *   Secrets:  TELEGRAM_BOT_TOKEN   (token del bot de @BotFather)
 *             OWNER_CHAT_ID        (chat de Telegram del dueño, para avisos y soporte)
 *             WEBHOOK_SECRET       (texto largo inventado, protege el webhook)
 *   Variables: BOT_USERNAME        (usuario del bot sin @, p. ej. VisaGloboBot)
 *              SITE                (https://visaglobo.com)
 *   Cron trigger: "0 7 * * *"      (resumen diario)
 *
 * Rutas:
 *   POST /api/alta      {email, lang, favs[]} → crea el código personal y devuelve el enlace t.me/<bot>?start=<código>
 *   POST /api/soporte   {msg, contact, lang}  → pasa la duda del chat de la web al Telegram del dueño
 *   POST /tg            webhook de Telegram (cabecera X-Telegram-Bot-Api-Secret-Token = WEBHOOK_SECRET)
 *
 * Planes: "free" (resumen semanal los lunes) y "premium" (resumen diario de sus países favoritos).
 * El paso a "premium" se hace SOLO cuando exista el cobro en Stripe (pendiente de autorización del dueño)
 * o a mano por el dueño con el comando /premium <código> desde su Telegram.
 */

const ALLOWED_ORIGINS = ["https://visaglobo.com", "https://www.visaglobo.com", "https://ivanjalda.github.io"];

const T = {
  es: {
    welcome: "✅ ¡Listo! Tu Telegram personal de VisaGlobo está activado.\n\nRecibirás aquí tus avisos de visados e inmigración según tu plan.\n\nEscríbeme cuando quieras: una persona del equipo te responderá.\n\n/plan — ver tu plan\n/stop — dejar de recibir avisos",
    unknown: "No encuentro ese código. Entra en https://visaglobo.com/#cuenta, date de alta gratis y pulsa el botón de Telegram.",
    stopped: "Has dejado de recibir avisos. Para volver, abre de nuevo tu enlace personal desde la web.",
    plan_free: "Tu plan: Gratis (resumen semanal los lunes). Premium: avisos diarios de tus países favoritos → https://visaglobo.com/#planes",
    plan_premium: "Tu plan: Premium ⭐ (avisos diarios de tus países favoritos).",
    received: "📩 Recibido. Te responderemos aquí lo antes posible. Recuerda: no compartas pasaporte ni datos sensibles.",
    daily: "🌍 VisaGlobo — tus avisos de hoy",
    weekly: "🌍 VisaGlobo — resumen de la semana",
    more: "Guías oficiales y tus favoritos:",
  },
  en: {
    welcome: "✅ Done! Your personal VisaGlobo Telegram is active.\n\nYou'll get your visa and immigration alerts here according to your plan.\n\nMessage me anytime: a team member will reply.\n\n/plan — see your plan\n/stop — stop alerts",
    unknown: "I can't find that code. Go to https://visaglobo.com/?lang=en#cuenta, sign up for free and tap the Telegram button.",
    stopped: "Alerts stopped. To come back, open your personal link again from the website.",
    plan_free: "Your plan: Free (weekly summary on Mondays). Premium: daily alerts for your favourite countries → https://visaglobo.com/?lang=en#planes",
    plan_premium: "Your plan: Premium ⭐ (daily alerts for your favourite countries).",
    received: "📩 Received. We'll reply here as soon as possible. Please don't share passport or sensitive data.",
    daily: "🌍 VisaGlobo — today's alerts",
    weekly: "🌍 VisaGlobo — weekly summary",
    more: "Official guides and your favourites:",
  },
};

function cors(req) {
  const o = req.headers.get("Origin") || "";
  return {
    "Access-Control-Allow-Origin": ALLOWED_ORIGINS.includes(o) ? o : ALLOWED_ORIGINS[0],
    "Access-Control-Allow-Methods": "POST, OPTIONS",
    "Access-Control-Allow-Headers": "Content-Type",
    "Vary": "Origin",
  };
}
const json = (obj, req, status = 200) =>
  new Response(JSON.stringify(obj), { status, headers: { "Content-Type": "application/json", ...cors(req) } });

const lang = (l) => (l === "en" ? "en" : "es");
const validEmail = (e) => typeof e === "string" && e.length < 200 && /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(e);
const clean = (s, n) => String(s || "").replace(/[<>]/g, "").slice(0, n);

function newCode() {
  const a = new Uint8Array(9);
  crypto.getRandomValues(a);
  return Array.from(a, (b) => "abcdefghjkmnpqrstuvwxyz23456789"[b % 31]).join("");
}

async function tg(env, method, body) {
  const r = await fetch(`https://api.telegram.org/bot${env.TELEGRAM_BOT_TOKEN}/${method}`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(body),
  });
  return r.ok;
}
const send = (env, chat_id, text) => tg(env, "sendMessage", { chat_id, text, disable_web_page_preview: true });

async function notifyOwner(env, text) {
  if (env.OWNER_CHAT_ID) await send(env, env.OWNER_CHAT_ID, text);
}

async function rateLimited(env, key, max) {
  const k = `rl:${key}:${new Date().toISOString().slice(0, 13)}`;
  const n = parseInt((await env.USERS.get(k)) || "0", 10) + 1;
  await env.USERS.put(k, String(n), { expirationTtl: 3700 });
  return n > max;
}

/* ---------- Alta desde la web ---------- */
async function alta(req, env) {
  const ip = req.headers.get("CF-Connecting-IP") || "x";
  if (await rateLimited(env, "alta:" + ip, 10)) return json({ ok: false, error: "rate" }, req, 429);
  let b;
  try { b = await req.json(); } catch { return json({ ok: false, error: "json" }, req, 400); }
  const email = String(b.email || "").trim().toLowerCase();
  if (!validEmail(email)) return json({ ok: false, error: "email" }, req, 400);
  const l = lang(b.lang);
  const favs = Array.isArray(b.favs) ? b.favs.filter((x) => /^[A-Z]{2}$/.test(x)).slice(0, 20) : [];

  let code = await env.USERS.get("email:" + email);
  let user = code ? JSON.parse((await env.USERS.get("user:" + code)) || "null") : null;
  const isNew = !user;
  if (!user) {
    code = newCode();
    user = { email, lang: l, plan: "free", favs, created: new Date().toISOString(), chat: null };
  } else {
    user.lang = l;
    if (favs.length) user.favs = favs;
  }
  await env.USERS.put("user:" + code, JSON.stringify(user));
  await env.USERS.put("email:" + email, code);
  if (isNew) await notifyOwner(env, `🆕 VisaGlobo: nueva alta gratis (${l.toUpperCase()}). Países: ${favs.join(", ") || "—"}`);
  return json({ ok: true, code, plan: user.plan, telegram: `https://t.me/${env.BOT_USERNAME}?start=${code}` }, req);
}

/* ---------- Soporte desde el chat de la web ---------- */
async function soporte(req, env) {
  const ip = req.headers.get("CF-Connecting-IP") || "x";
  if (await rateLimited(env, "sop:" + ip, 6)) return json({ ok: false, error: "rate" }, req, 429);
  let b;
  try { b = await req.json(); } catch { return json({ ok: false }, req, 400); }
  const msg = clean(b.msg, 1500);
  if (!msg) return json({ ok: false }, req, 400);
  await notifyOwner(env, `💬 VisaGlobo · duda desde la web (${lang(b.lang).toUpperCase()})\nContacto: ${clean(b.contact, 200) || "—"}\n\n${msg}`);
  return json({ ok: true }, req);
}

/* ---------- Webhook de Telegram ---------- */
async function webhook(req, env) {
  if (req.headers.get("X-Telegram-Bot-Api-Secret-Token") !== env.WEBHOOK_SECRET) return new Response("no", { status: 403 });
  const u = await req.json();
  if (u.callback_query) {
    const cq = u.callback_query;
    if (String(cq.from && cq.from.id) === String(env.OWNER_CHAT_ID) && String(cq.data || "").startsWith("nv:")) {
      await env.USERS.put("veto:" + cq.data.slice(3), "1", { expirationTtl: 60 * 60 * 24 * 30 });
      await tg(env, "answerCallbackQuery", { callback_query_id: cq.id, text: "🚫 Cancelada: no se publicará." });
      if (cq.message) await tg(env, "editMessageCaption", { chat_id: cq.message.chat.id, message_id: cq.message.message_id, caption: "🚫 Cancelada. Esta publicación no saldrá." });
    }
    return new Response("ok");
  }
  const m = u.message;
  if (!m || !m.chat) return new Response("ok");
  const chat = String(m.chat.id);
  const text = (m.text || "").trim();
  const isOwner = chat === String(env.OWNER_CHAT_ID);

  // El dueño responde a un mensaje reenviado → se envía al usuario
  if (isOwner && m.reply_to_message) {
    const tag = (m.reply_to_message.text || "").match(/#u(\d+)/);
    if (tag) { await send(env, tag[1], text); await send(env, chat, "✅ Enviado."); return new Response("ok"); }
  }
  // Comandos del dueño
  if (isOwner && text.startsWith("/premium ")) {
    const code = text.split(/\s+/)[1];
    const user = JSON.parse((await env.USERS.get("user:" + code)) || "null");
    if (!user) { await send(env, chat, "Código no encontrado."); return new Response("ok"); }
    user.plan = "premium";
    await env.USERS.put("user:" + code, JSON.stringify(user));
    if (user.chat) await send(env, user.chat, T[user.lang].plan_premium);
    await send(env, chat, "⭐ Activado Premium.");
    return new Response("ok");
  }

  if (text.startsWith("/start")) {
    const code = text.split(/\s+/)[1] || "";
    const user = code && JSON.parse((await env.USERS.get("user:" + code)) || "null");
    if (!user) { await send(env, chat, T.es.unknown + "\n\n" + T.en.unknown); return new Response("ok"); }
    user.chat = chat;
    await env.USERS.put("user:" + code, JSON.stringify(user));
    await env.USERS.put("chat:" + chat, code);
    await addToList(env, code);
    await send(env, chat, T[user.lang].welcome);
    await notifyOwner(env, `📲 VisaGlobo: un suscriptor (${user.plan}) ha activado su Telegram personal.`);
    return new Response("ok");
  }
  const code = await env.USERS.get("chat:" + chat);
  const user = code ? JSON.parse((await env.USERS.get("user:" + code)) || "null") : null;
  const L = user ? user.lang : "es";
  if (text === "/stop" && user) {
    user.chat = null;
    await env.USERS.put("user:" + code, JSON.stringify(user));
    await env.USERS.delete("chat:" + chat);
    await send(env, chat, T[L].stopped);
    return new Response("ok");
  }
  if (text === "/plan") {
    await send(env, chat, user ? T[L][user.plan === "premium" ? "plan_premium" : "plan_free"] : T.es.unknown);
    return new Response("ok");
  }
  // Cualquier otro mensaje → soporte humano (al Telegram del dueño)
  if (text && !isOwner) {
    if (await rateLimited(env, "msg:" + chat, 20)) return new Response("ok");
    await notifyOwner(env, `💬 VisaGlobo · mensaje de suscriptor (${user ? user.plan : "sin alta"}) #u${chat}\nResponde a este mensaje para contestarle.\n\n${clean(text, 1500)}`);
    await send(env, chat, T[L].received);
  }
  return new Response("ok");
}

async function addToList(env, code) {
  const list = JSON.parse((await env.USERS.get("list")) || "[]");
  if (!list.includes(code)) { list.push(code); await env.USERS.put("list", JSON.stringify(list)); }
}

/* ---------- Resumen diario / semanal ---------- */
async function daily(env) {
  const site = env.SITE || "https://visaglobo.com";
  let news = [];
  try { news = (await (await fetch(site + "/data/news_feed.json", { cf: { cacheTtl: 0 } })).json()).items || []; } catch {}
  if (!news.length) return;
  const monday = new Date().getUTCDay() === 1;
  const list = JSON.parse((await env.USERS.get("list")) || "[]");
  let sent = 0;
  for (const code of list) {
    const user = JSON.parse((await env.USERS.get("user:" + code)) || "null");
    if (!user || !user.chat) continue;
    const premium = user.plan === "premium";
    if (!premium && !monday) continue;
    const L = user.lang;
    const items = news.filter((n) => n.lang === L).slice(0, premium ? 6 : 4);
    const lines = items.map((n) => `• ${n.title}\n  ${n.url}`).join("\n");
    const favs = (user.favs || []).length ? `\n\n${T[L].more} ${site}/?lang=${L}#cuenta` : `\n\n${T[L].more} ${site}/?lang=${L}#guias`;
    await send(env, user.chat, `${premium ? T[L].daily : T[L].weekly}\n\n${lines}${favs}`);
    sent++;
  }
  await notifyOwner(env, `📤 VisaGlobo: resumen enviado a ${sent} suscriptores.`);
}

export default {
  async fetch(req, env) {
    const url = new URL(req.url);
    if (req.method === "OPTIONS") return new Response(null, { headers: cors(req) });
    try {
      if (req.method === "POST" && url.pathname === "/api/alta") return await alta(req, env);
      if (req.method === "POST" && url.pathname === "/api/soporte") return await soporte(req, env);
      if (req.method === "POST" && url.pathname === "/tg") return await webhook(req, env);
      if (req.method === "GET" && url.pathname === "/api/veto") {
        const id = (url.searchParams.get("id") || "").slice(0, 80);
        return new Response(JSON.stringify({ veto: !!(id && (await env.USERS.get("veto:" + id))) }), { headers: { "Content-Type": "application/json" } });
      }
    } catch (e) {
      await notifyOwner(env, "⚠️ VisaGlobo bot: error " + (e && e.message));
      return new Response("error", { status: 500 });
    }
    return new Response("VisaGlobo", { status: 200 });
  },
  async scheduled(_event, env, ctx) {
    ctx.waitUntil(daily(env));
  },
};
