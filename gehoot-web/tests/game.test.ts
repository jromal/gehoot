import { describe, it, expect } from 'vitest'
import { addPoints } from '../src/utils/score'

describe('score utils', () => {
  it('addPoints accumulates points', () => {
    expect(addPoints(0, 10)).toBe(10)
    expect(addPoints(10, 10)).toBe(20)
  })
})
