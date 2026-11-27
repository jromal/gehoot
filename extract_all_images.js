const fs = require("fs");
const targetCodes = ["US","CN","IN","BR","RU","AU","CA","DE","FR","ES","IT","JP","ZA","AR","EG"];

// Extract flags
const flagCsv = fs.readFileSync("legacy/data/countries/data_flags.csv", "utf8");
const flagLines = flagCsv.split("\n");
fs.mkdirSync("public/flags", { recursive: true });
let flagCount = 0;
for (const line of flagLines) {
  const parts = line.split(";");
  const code = parts[0];
  if (targetCodes.includes(code)) {
    const buf = Buffer.from(parts[1], "base64");
    fs.writeFileSync(`public/flags/${code}.png`, buf);
    flagCount++;
  }
}
console.log(`Flags: ${flagCount} extracted`);

// Extract silhouettes
const silCsv = fs.readFileSync("legacy/data/countries/data_silhouettes.csv", "utf8");
const silLines = silCsv.split("\n");
fs.mkdirSync("public/silhouettes", { recursive: true });
let silCount = 0;
for (const line of silLines) {
  const parts = line.split(";");
  const code = parts[0];
  if (targetCodes.includes(code)) {
    const buf = Buffer.from(parts[1], "base64");
    fs.writeFileSync(`public/silhouettes/${code}.png`, buf);
    silCount++;
  }
}
console.log(`Silhouettes: ${silCount} extracted`);
