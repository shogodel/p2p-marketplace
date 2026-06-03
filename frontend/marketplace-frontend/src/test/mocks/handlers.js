import { rest } from 'msw';
import { API_BASE_URL, ENDPOINTS } from '../../config/api';

export const FAKE_JWT_TOKEN = 'fake-jwt-token';

export const handlers = [
  // Registration handler
  rest.post(`${API_BASE_URL}${ENDPOINTS.register}`, async (req, res, ctx) => {
    const { email, password, username, role } = await req.json();

    // Validate required fields
    if (!email || !password || !username || !role) {
      return res(
        ctx.status(400),
        ctx.json({
          success: false,
          message: 'All fields are required'
        })
      );
    }

    // Check for existing email
    if (email === 'existing@example.com') {
      return res(
        ctx.status(400),
        ctx.json({
          success: false,
          message: 'Email already exists'
        })
      );
    }

    // Successful registration
    return res(
      ctx.delay(100), // Add realistic delay
      ctx.status(201),
      ctx.json({
        success: true,
        data: {
          user: {
            id: '123',
            username,
            email,
            role
          }
        }
      })
    );
  }),

  // Login handler
  rest.post(`${API_BASE_URL}${ENDPOINTS.login}`, async (req, res, ctx) => {
    const { email, password } = await req.json();

    if (email === 'existing@example.com' && password === 'correctpassword') {
      return res(
        ctx.status(200),
        ctx.json({
          success: true,
          data: {
            token: FAKE_JWT_TOKEN,
            user: {
              id: '123',
              username: 'TestUser',
              email: 'existing@example.com',
              role: 'PROVIDER'
            }
          }
        })
      );
    }

    return res(
      ctx.status(401),
      ctx.json({
        success: false,
        message: 'Invalid credentials'
      })
    );
  }),

  // Profile endpoints
  rest.get('/api/users/:userId/profile', (req, res, ctx) => {
    const { userId } = req.params;
    return res(
      ctx.status(200),
      ctx.json({
        id: userId,
        username: 'TestUser',
        avatar_url: 'test.jpg',
        role: 'PROVIDER',
        services: []
      })
    );
  }),

  // Services endpoints
  rest.get('/api/services', (req, res, ctx) => {
    return res(
      ctx.status(200),
      ctx.json({
        services: [
          {
            id: '1',
            title: 'Tarot Reading',
            description: 'Mystic card reading session',
            price: 50.00
          }
        ]
      })
    );
  }),

  // New registration handler
  rest.post(`${API_BASE_URL}/auth/register`, async (req, res, ctx) => {
    const { email } = await req.json();

    if (email === 'existing@example.com') {
      return res(
        ctx.status(400),
        ctx.json({
          success: false,
          message: 'Email already exists'
        })
      );
    }

    return res(
      ctx.status(201),
      ctx.json({
        success: true,
        message: 'Registration successful'
      })
    );
  }),

  // Buyer registration
  rest.post(`${API_BASE_URL}${ENDPOINTS.buyerRegister}`, async (req, res, ctx) => {
    const { email } = await req.json();

    if (email === 'existing@example.com') {
      return res(
        ctx.status(400),
        ctx.json({
          success: false,
          message: 'Email already exists'
        })
      );
    }

    return res(
      ctx.status(201),
      ctx.json({
        success: true,
        message: 'Registration successful',
        data: {
          user: {
            email,
            role: 'BUYER',
            id: 'buyer-123'
          }
        }
      })
    );
  }),

  // Seller registration
  rest.post(`${API_BASE_URL}/auth/seller/register`, async (req, res, ctx) => {
    const { email, businessName } = await req.json();

    if (email === 'existing@example.com') {
      return res(
        ctx.status(400),
        ctx.json({
          success: false,
          message: 'Email already exists'
        })
      );
    }

    return res(
      ctx.status(201),
      ctx.json({
        success: true,
        message: 'Seller registration successful',
        data: {
          user: {
            email,
            businessName,
            role: 'SELLER',
            id: 'seller-123'
          }
        }
      })
    );
  }),

  // Seeker registration
  rest.post(`${API_BASE_URL}${ENDPOINTS.seekerRegister}`, async (req, res, ctx) => {
    const { email, first_name, last_name, password } = await req.json();

    if (!email || !first_name || !last_name || !password) {
      return res(
        ctx.status(400),
        ctx.json({
          success: false,
          message: 'All fields are required'
        })
      );
    }

    if (email === 'existing@example.com') {
      return res(
        ctx.status(400),
        ctx.json({
          success: false,
          message: 'Email already registered'
        })
      );
    }

    return res(
      ctx.status(201),
      ctx.json({
        success: true,
        message: 'Seeker registration successful',
        data: {
          user: {
            email,
            first_name,
            last_name,
            role: 'SEEKER'
          }
        }
      })
    );
  })
];