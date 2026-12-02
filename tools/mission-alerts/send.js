// Sends one "new mission" notification to everyone who turned on Mission alerts.
// Runs on GitHub every 15 minutes. It only looks at missions a moderator approved
// since the last run, and it never sends personal info: just the level and app name.
const admin = require("firebase-admin");

admin.initializeApp({ credential: admin.credential.cert(JSON.parse(process.env.FIREBASE_SERVICE_ACCOUNT)) });
const db = admin.firestore();

(async () => {
  const stateRef = db.doc("meta/alerts");
  const state = await stateRef.get();
  const now = Date.now();
  if (!state.exists) {            // first run: start from now, don't alert about old missions
    await stateRef.set({ last: now });
    console.log("First run. Starting from now.");
    return;
  }
  const last = state.data().last || now;
  const snap = await db.collection("approvals").where("at", ">", last).get();
  const missions = [];
  for (const d of snap.docs) {
    if ((d.data().at || 0) > now) continue;   // scheduled for later: alert when it goes live
    const n = await db.doc("nominations/" + d.id).get();
    if (n.exists && !n.data().example) missions.push(n.data());
  }
  await stateRef.set({ last: now });
  if (!missions.length) { console.log("No new missions."); return; }

  const one = missions.length === 1 ? missions[0] : null;
  const title = one ? "New Level " + (one.level || 1) + " mission on " + (one.platform || "social media") : missions.length + " new missions";
  const body = one ? "Someone needs backup. Tap to help." : "The crew needs you. Tap to see them.";
  await admin.messaging().send({
    topic: "missions",
    notification: { title, body },
    android: { priority: "high", notification: { icon: "ic_stat_crew", color: "#2F5BEA", channelId: "missions" } },
    apns: { payload: { aps: { sound: "default" } } }
  });
  console.log("Sent:", title);
})().catch(e => { console.error(e); process.exit(1); });
