// Minimal MCP client (stdio, no dependencies). Starts a server, lists its tools and calls check_place_rules.
// Usage: node client.mjs node /path/to/mcp-server.js
//        node client.mjs npx -y github:openplacerules/openplacerules.github.io
import { spawn } from "node:child_process";

const [cmd, ...args] = process.argv.slice(2);
const server = spawn(cmd, args, { stdio: ["pipe", "pipe", "inherit"] });
const pending = new Map();
let buf = "";
server.stdout.on("data", (chunk) => {
  buf += chunk;
  for (let i; (i = buf.indexOf("\n")) >= 0; ) {
    const line = buf.slice(0, i).trim();
    buf = buf.slice(i + 1);
    if (line) { const msg = JSON.parse(line); pending.get(msg.id)?.(msg); }
  }
});
let nextId = 1;
const rpc = (method, params) => new Promise((resolve) => {
  const id = nextId++;
  pending.set(id, resolve);
  server.stdin.write(JSON.stringify({ jsonrpc: "2.0", id, method, params }) + "\n");
});

await rpc("initialize", { protocolVersion: "2025-06-18", capabilities: {}, clientInfo: { name: "demo", version: "1" } });
server.stdin.write(JSON.stringify({ jsonrpc: "2.0", method: "notifications/initialized" }) + "\n");

const { result: { tools } } = await rpc("tools/list", {});
console.log("tools:", tools.map((t) => t.name).join(", "));

// Sistine Chapel, "can I record here?"
const call = await rpc("tools/call", {
  name: "check_place_rules",
  arguments: { lat: 41.90293, lng: 12.4544, activity: "recording" },
});
const answer = JSON.parse(call.result.content[0].text);
console.log(answer.answer, "|", answer.matches[0].name, "|", answer.matches[0].source);
console.log(call.result.content[1].text); // the disclaimer: show it to the user
server.kill();
