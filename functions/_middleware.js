// পুরনো ঠিকানা (chakrirpathshala.pages.dev) আর www থেকে নতুন ডোমেনে 301 — Google-এ পুরনো পাতার মান নতুনটায় যায়।
// /tp/ বাদ (Topmate-এর কাজের স্ক্রিপ্ট অন্য সাইট থেকে fetch করে)।
const MAIN = "chakrirpathshala.in";
export async function onRequest(ctx) {
  const u = new URL(ctx.request.url);
  if (u.hostname !== MAIN && !u.pathname.startsWith("/tp/")) {
    u.hostname = MAIN; u.protocol = "https:"; u.port = "";
    return Response.redirect(u.toString(), 301);
  }
  return ctx.next();
}
