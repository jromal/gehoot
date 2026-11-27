const fs = require("fs");

// Read population.csv
const popLines = fs.readFileSync("legacy/data/cities/population.csv", "utf8").split("\n").filter(l => l.trim());
const popData = {};
for (let i = 1; i < popLines.length; i++) {
  const parts = popLines[i].split(";");
  if (parts.length >= 3) popData[parts[0]] = { name: parts[2], population: parseFloat(parts[1]) || 0 };
}

// Read latitude.csv
const latLines = fs.readFileSync("legacy/data/cities/latitude.csv", "utf8").split("\n").filter(l => l.trim());
const latData = {};
for (let i = 1; i < latLines.length; i++) {
  const parts = latLines[i].split(";");
  if (parts.length >= 3) latData[parts[0]] = { latitude: parseFloat(parts[1]) || 0 };
}

// Read longitude.csv
const lonLines = fs.readFileSync("legacy/data/cities/longitude.csv", "utf8").split("\n").filter(l => l.trim());
const lonData = {};
for (let i = 1; i < lonLines.length; i++) {
  const parts = lonLines[i].split(";");
  if (parts.length >= 3) lonData[parts[0]] = { longitude: parseFloat(parts[1]) || 0 };
}

const cities = [];
for (const code of Object.keys(popData)) {
  const p = popData[code];
  cities.push({
    id: code,
    name: p.name.trim(),
    country: "",
    population: p.population,
    latitude: latData[code]?.latitude || 0,
    longitude: lonData[code]?.longitude || 0
  });
}

fs.writeFileSync("src/data/cities.json", JSON.stringify(cities, null, 2));
console.log(`Wrote ${cities.length} cities to src/data/cities.json`);
