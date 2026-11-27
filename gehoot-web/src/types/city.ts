export interface CityData {
  population: number
  latitude: number
  longitude: number
}

export interface City {
  id: string
  name: string
  country: string
  data: CityData
}
