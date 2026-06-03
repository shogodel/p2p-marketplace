import { setupServer } from 'msw/node';
import { handlers } from './handlers';

export const server = setupServer(...handlers);

if (process.env.NODE_ENV === 'development') {
  server.events.on('request:start', ({ request }) => {
    console.log('MSW intercepted:', request.method, request.url.href);
  });

  server.events.on('request:unhandled', ({ request }) => {
    console.error('MSW unhandled request:', request.method, request.url.href);
  });
}

// Add response transformer
const defaultConfig = {
  delay: process.env.NODE_ENV === 'test' ? 0 : 400,
  onUnhandledRequest: process.env.NODE_ENV === 'test' ? 'error' : 'bypass'
};

// Response wrapper for consistent format
export const responseWrapper = (data, status = 200) => {
  return rest.response(
    (res, ctx) => {
      return res(
        ctx.delay(defaultConfig.delay),
        ctx.status(status),
        ctx.json({
          success: status >= 200 && status < 300,
          data: status >= 200 && status < 300 ? data : null,
          error: status >= 400 ? data : null
        })
      );
    }
  );
};