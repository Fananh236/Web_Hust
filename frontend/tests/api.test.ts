import { AxiosError, CanceledError, type AxiosResponse, type InternalAxiosRequestConfig } from 'axios'
import { afterEach, describe, expect, it } from 'vitest'

import { api } from '@/services/api'

const originalAdapter = api.defaults.adapter

/** Thay tầng mạng để test không cần backend. */
function failWith(status: number, data: unknown) {
  api.defaults.adapter = async (config: InternalAxiosRequestConfig) => {
    const response = { status, data, config, headers: {}, statusText: '' } as AxiosResponse
    throw new AxiosError('failed', AxiosError.ERR_BAD_RESPONSE, config, null, response)
  }
}

describe('api client', () => {
  afterEach(() => {
    api.defaults.adapter = originalAdapter
  })

  it('reads its base URL from the environment and sets a timeout', () => {
    expect(api.getUri({ url: '/products/ping' })).toBe('http://api.test/api/v1/products/ping')
    expect(api.defaults.timeout).toBe(10_000)
  })

  it('exposes the backend error code, message and status', async () => {
    failWith(404, { error: { code: 'NOT_FOUND', message: 'Not Found' } })
    await expect(api.get('/missing')).rejects.toMatchObject({
      name: 'ApiError',
      code: 'NOT_FOUND',
      message: 'Not Found',
      status: 404,
    })
  })

  it.each(['<html>Bad Gateway</html>', '', null, { error: 'bad' }])(
    'falls back when the error body is not standard: %j',
    async (body) => {
      failWith(502, body)
      await expect(api.get('/any')).rejects.toMatchObject({ code: 'HTTP_ERROR', status: 502 })
    },
  )

  it.each([
    [AxiosError.ECONNABORTED, 'TIMEOUT'],
    [AxiosError.ERR_NETWORK, 'NETWORK_ERROR'],
  ])('maps %s to %s', async (axiosCode, code) => {
    api.defaults.adapter = async (config) => {
      throw new AxiosError('failed', axiosCode, config)
    }
    await expect(api.get('/any')).rejects.toMatchObject({ code, status: undefined })
  })

  it('keeps cancellations distinguishable from errors', async () => {
    api.defaults.adapter = async () => {
      throw new CanceledError()
    }
    await expect(api.get('/any')).rejects.toBeInstanceOf(CanceledError)
  })
})
