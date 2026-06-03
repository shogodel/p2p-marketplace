import '@testing-library/jest-dom';
import 'whatwg-fetch';
import { server } from '../mocks/server';
import { storageMock } from './storage-mock';

// Configure Jest timeout
jest.setTimeout(30000);

// Setup fetch timeout
const originalFetch = global.fetch;
global.fetch = async (...args) => {
  const [url, options] = args;
  const timeout = options?.timeout || 5000;
  
  const controller = new AbortController();
  const timeoutId = setTimeout(() => controller.abort(), timeout);
  
  try {
    const response = await originalFetch(url, {
      ...options,
      signal: controller.signal,
    });
    return response;
  } finally {
    clearTimeout(timeoutId);
  }
};

// Setup localStorage mock
Object.defineProperty(window, 'localStorage', {
  value: storageMock,
  writable: true
});

// Store original console methods
const originalConsole = {
  error: console.error,
  warn: console.warn,
  log: console.log
};

// Setup console mocks
console.error = jest.fn((...args) => {
  if (!args[0]?.includes('Warning:')) {
    originalConsole.error.apply(console, args);
  }
});

console.warn = jest.fn((...args) => {
  if (!args[0]?.includes('Warning:')) {
    originalConsole.warn.apply(console, args);
  }
});

beforeAll(() => {
  server.listen({
    onUnhandledRequest: 'error',
    waitForReady: true
  });
});

beforeEach(() => {
  storageMock.clear();
  jest.clearAllMocks();
  server.resetHandlers();
});

afterEach(() => {
  jest.clearAllTimers();
  localStorage.clear();
});

afterAll(() => {
  server.close();
  // Restore original implementations
  console.error = originalConsole.error;
  console.warn = originalConsole.warn;
  console.log = originalConsole.log;
  global.fetch = originalFetch;
});