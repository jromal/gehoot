export interface CountryData {
  id: string
  name: string
  flag: string
  population: number
  surface: number
  max_elevation: number
  density: number
}

export interface CityData {
  id: string
  name: string
  country: string
  population: number
  latitude: number
  longitude: number
}

export interface DatasetConfig {
  datasets: {
    countries: {
      label: string
      categories: Record<string, { type: string; unit: string }>
      game_modes: Record<string, string[]>
    }
    cities: {
      label: string
      categories: Record<string, { type: string; unit: string }>
      game_modes: Record<string, string[]>
    }
  }
}
