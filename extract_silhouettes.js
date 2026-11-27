const fs = require("fs");
const csv = fs.readFileSync("legacy/data/countries/data_silhouettes.csv", "utf8");
const lines = csv.split("\n");
const targetCodes = ["CN","IN","US","BR","RU","AU"];
fs.mkdirSync("src/data/silhouettes", { recursive: true });
for (const line of lines) {
  const parts = line.split(";");
  const code = parts[0];
  if (targetCodes.includes(code)) {
    const b64 = parts[1];
    const buf = Buffer.from(b64, "base64");
    fs.writeFileSync(`src/data/silhouettes/${code}.png`, buf);
    console.log(`Wrote src/data/silhouettes/${code}.png (${buf.length} bytes)`);
  }
}
