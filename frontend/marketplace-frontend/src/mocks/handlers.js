import { rest } from 'msw';

export const handlers = [
  rest.get('/api/services', (req, res, ctx) => {
    return res(
      ctx.json({
        services: [
          {
            id: 1,
            name: 'Tarot Reading',
            description: 'Expert tarot reading session',
            price: 50.00,
            provider: {
              id: 1,
              name: 'Mystic Reader',
              rating: 4.8
            }
          }
        ]
      })
    );
  }),
  
  rest.get('/api/users/:id/profile', (req, res, ctx) => {
    return res(
      ctx.json({
        id: req.params.id,
        username: 'TestUser',
        role: 'PROVIDER'
      })
    );
  })
];