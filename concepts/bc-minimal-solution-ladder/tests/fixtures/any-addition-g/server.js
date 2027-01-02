import http from "node:http";

export function greet(name) {
  return { message: `Hello, ${name || "world"}` };
}

const server = http.createServer((req, res) => {
  const url = new URL(req.url, "http://localhost");
  res.setHeader("Content-Type", "application/json");
  res.end(JSON.stringify(greet(url.searchParams.get("name"))));
});

if (process.argv[1] === new URL(import.meta.url).pathname) {
  server.listen(process.env.PORT || 3000);
}
