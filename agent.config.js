// Tarot Master WebApp configuration — the only app-specific file of the
// framework WebApp shell. Profiles come from here for first paint and
// from the Worker's /api/state after load.
window.AGENT_CONFIG = {
  apiBase: "https://tarot-bot.vibetech-webagent.workers.dev",
  botUsername: "TaroZaraBot",
  title: "Tarot Master",
  placeholder: "Ask the cards…",
  loadingText: "Shuffling the deck…",
  attachments: true,
  footerHtml: "Tap the master to change profile · Tarot Master WebApp — the daily card runs in the @TaroZaraBot chat, on schedule.",
  loadError: "I could not load our conversation. Close me and reopen from the bot chat with the menu button.",
  noIdentity: "I can't see who you are in this browser. Open me from the bot chat — the menu button — and our whole conversation will be here.",
  sendError: "The cards are silent right now — the connection failed. Tap this message to try again.",
  thinkingText: "consulting the cards…",
  stillThinkingText: "still consulting — readings can take a little while…",
  prayerDone: "It is done — the reading is also in our chat.",
  defaultPersona: "tarot",
  profiles: [
    { id: "tarot", name: "Madame Zara", animation: "assets/tarot-zara.mp4",
      greet: "Welcome, welcome — I am Madame Zara. Sit down, the candles are already lit.\n\nAsk me anything and I will read the cards for you. You can also send a photo of your own spread, and I will read the cards I see.\n\nEvery morning at eight, New York time, I will draw one card for your day — /stop ends that any time.\n\nNow tell me: what is on your heart today?" }
  ]
};
