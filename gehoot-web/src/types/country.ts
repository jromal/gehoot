export interface CountryData {
  population: number
  surface: number
  max_elevation: number
  density: number
  flag: string
  silhouette: string
}

export interface Country {
  id: string
  name: string
  data: CountryData
}
