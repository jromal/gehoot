export const CATS_COUNTRIES = [
  { key: 'flag', label: 'Flag', type: 'image', modes: ['assign', 'guess'] },
  { key: 'silhouette', label: 'Silhouette', type: 'image', modes: ['assign', 'guess'] },
  { key: 'population', label: 'Population', type: 'number', unit: 'M', modes: ['assign', 'guess', 'sort', 'compare'] },
  { key: 'surface', label: 'Surface', type: 'number', unit: 'km²', modes: ['assign', 'guess', 'sort', 'compare'] },
  { key: 'max_elevation', label: 'Max. Elevation', type: 'number', unit: 'm', modes: ['assign', 'guess', 'sort', 'compare'] },
  { key: 'density', label: 'Density', type: 'number', unit: '/km²', modes: ['assign', 'guess', 'sort', 'compare'] }
]

export const CATS_CITIES = [
  { key: 'population', label: 'Population', type: 'number', unit: 'M', modes: ['assign', 'guess', 'sort', 'compare'] },
  { key: 'latitude', label: 'Latitude', type: 'number', unit: '°', modes: ['assign', 'guess', 'sort', 'compare'] },
  { key: 'longitude', label: 'Longitude', type: 'number', unit: '°', modes: ['assign', 'guess', 'sort', 'compare'] }
]
