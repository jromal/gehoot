const fs = require("fs");
const targetCodes = ["US","CN","IN","BR","RU","AU","CA","DE","FR","ES","IT","JP","ZA","AR","EG"];

// Read population.csv - skip header, split by ;
const popLines = fs.readFileSync("legacy/data/countries/population.csv", "utf8").split("\n").filter(l => l.trim());
const popData = {};
for (let i = 1; i < popLines.length; i++) {
  const parts = popLines[i].split(";");
  if (parts.length >= 3) popData[parts[0]] = { name: parts[2], population: parseFloat(parts[1]) || 0 };
}

// Read surface.csv
const surfLines = fs.readFileSync("legacy/data/countries/surface.csv", "utf8").split("\n").filter(l => l.trim());
const surfData = {};
for (let i = 1; i < surfLines.length; i++) {
  const parts = surfLines[i].split(";");
  if (parts.length >= 3) surfData[parts[0]] = { surface: parseFloat(parts[1]) || 0 };
}

// Read max_elevation.csv
const elevLines = fs.readFileSync("legacy/data/countries/max_elevation.csv", "utf8").split("\n").filter(l => l.trim());
const elevData = {};
for (let i = 1; i < elevLines.length; i++) {
  const parts = elevLines[i].split(";");
  if (parts.length >= 3) elevData[parts[0]] = { max_elevation: parseFloat(parts[1]) || 0 };
}

// Read density.csv
const densLines = fs.readFileSync("legacy/data/countries/density.csv", "utf8").split("\n").filter(l => l.trim());
const densData = {};
for (let i = 1; i < densLines.length; i++) {
  const parts = densLines[i].split(";");
  if (parts.length >= 3) densData[parts[0]] = { density: parseFloat(parts[1]) || 0 };
}

const COUNTRY_NAMES_ES = {
  "US": "Estados Unidos", "CN": "China", "IN": "India", "BR": "Brasil", "RU": "Rusia",
  "AU": "Australia", "CA": "Canadá", "DE": "Alemania", "FR": "Francia", "ES": "España",
  "IT": "Italia", "JP": "Japón", "ZA": "Sudáfrica", "AR": "Argentina", "EG": "Egipto",
  "MX": "México", "CO": "Colombia", "CL": "Chile", "PE": "Perú", "VE": "Venezuela",
  "GB": "Reino Unido", "IT": "Italia", "NL": "Países Bajos", "SE": "Suecia",
  "NO": "Noruega", "DK": "Dinamarca", "FI": "Finlandia", "PL": "Polonia",
  "CZ": "República Checa", "GR": "Grecia", "TR": "Turquía", "IL": "Israel",
  "AE": "Emiratos Árabes Unidos", "SA": "Arabia Saudita", "KR": "Corea del Sur",
  "CN": "China", "JP": "Japón", "TH": "Tailandia", "VN": "Vietnam",
  "ID": "Indonesia", "MY": "Malasia", "PH": "Filipinas", "SG": "Singapur",
  "KR": "Corea del Sur", "TW": "Taiwán", "HK": "Hong Kong", "MO": "Macao",
  "VN": "Vietnam", "LA": "Laos", "KH": "Camboya", "MM": "Birmania",
  "BN": "Brunéi", "TL": "Timor Oriental", "PG": "Papúa Nueva Guinea",
  "FJ": "Fiyi", "SB": "Islas Salomón", "VU": "Vanuatu", "NC": "Nueva Caledonia",
  "PF": "Polinesia Francesa", "WS": "Samoa", "TO": "Tonga", "KI": "Kiribati",
  "NR": "Nauru", "TV": "Tuvalu", "PW": "Palaos", "MH": "Islas Marshall",
  "FM": "Micronesia", "CK": "Islas Cook", "NU": "Niue", "TK": "Tokelau",
  "WF": "Wallis y Futuna", "PF": "Polinesia Francesa", "SB": "Islas Salomón",
  "VU": "Vanuatu", "NZ": "Nueva Zelanda", "AU": "Australia"
};

const COUNTRY_NAMES_DE = {
  "US": "Vereinigte Staaten", "CN": "China", "IN": "Indien", "BR": "Brasilien", "RU": "Russland",
  "AU": "Australien", "CA": "Kanada", "DE": "Deutschland", "FR": "Frankreich", "ES": "Spanien",
  "IT": "Italien", "JP": "Japan", "ZA": "Südafrika", "AR": "Argentinien", "EG": "Ägypten",
  "MX": "Mexiko", "CO": "Kolumbien", "CL": "Chile", "PE": "Perú", "VE": "Venezuela",
  "GB": "Vereinigtes Königreich", "NL": "Niederlande", "SE": "Schweden",
  "NO": "Norwegen", "DK": "Dänemark", "FI": "Finnland", "PL": "Polen",
  "CZ": "Tschechien", "GR": "Griechenland", "TR": "Türkei", "IL": "Israel",
  "AE": "Vereinigte Arabische Emirate", "SA": "Saudi-Arabien", "KR": "Südkorea",
  "TH": "Thailand", "VN": "Vietnam", "ID": "Indonesien", "MY": "Malaysia",
  "PH": "Philippinen", "SG": "Singapur", "TW": "Taiwan", "HK": "Hongkong",
  "MO": "Macao", "LA": "Laos", "KH": "Kambodscha", "MM": "Myanmar",
  "BN": "Brunei", "TL": "Osttimor", "PG": "Papua-Neuguinea", "FJ": "Fidschi",
  "SB": "Salomonen", "VU": "Vanuatu", "NC": "Neukaledonien", "PF": "Französisch-Polynesien",
  "WS": "Samoa", "TO": "Tonga", "KI": "Kiribati", "NR": "Nauru",
  "TV": "Tuvalu", "PW": "Palau", "MH": "Marshallinseln", "FM": "Mikronesien",
  "CK": "Cookinseln", "NU": "Niue", "TK": "Tokelau", "WF": "Wallis und Futuna",
  "NZ": "Neuseeland", "AU": "Australien"
};

const countries = [];
for (const code of Object.keys(popData)) {
  const p = popData[code];
  countries.push({
    id: code,
    name: p.name.trim(),
    name_es: COUNTRY_NAMES_ES[code] || p.name.trim(),
    name_de: COUNTRY_NAMES_DE[code] || p.name.trim(),
    flag: `flags/${code.toLowerCase()}.png`,
    silhouette: `silhouettes/${code.toLowerCase()}.png`,
    population: p.population,
    surface: surfData[code]?.surface || 0,
    max_elevation: elevData[code]?.max_elevation || 0,
    density: densData[code]?.density || 0
  });
}

fs.writeFileSync("src/data/countries.json", JSON.stringify(countries, null, 2));
console.log(`Wrote ${countries.length} countries to src/data/countries.json`);

// Count which have images
const fs2 = require("fs");
const flags = fs2.readdirSync("public/flags").map(f => f.replace(".png",""));
const silhouettes = fs2.readdirSync("public/silhouettes").map(f => f.replace(".png",""));
const withFlag = countries.filter(c => flags.map(f => f.toLowerCase()).includes(c.id.toLowerCase())).length;
const withSil = countries.filter(c => silhouettes.map(s => s.toLowerCase()).includes(c.id.toLowerCase())).length;
console.log(`Countries with flag image: ${withFlag}/${countries.length}`);
console.log(`Countries with silhouette image: ${withSil}/${countries.length}`);
