import React from 'react';
import { render, screen, waitFor, fireEvent } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { MemoryRouter } from 'react-router-dom';
import { rest } from 'msw';
import { API_BASE_URL, ENDPOINTS } from '../../../../config/api';
import SeekerRegistration from '../../Seeker/SeekerRegistration';
import { server } from '../../../../test/mocks/server';

jest.mock('react-router-dom', () => ({
  ...jest.requireActual('react-router-dom'),
  useNavigate: () => jest.fn()
}));

describe('SeekerRegistration Integration', () => {
  beforeAll(() => {
    server.listen();
  });

  afterEach(() => {
    server.resetHandlers();
    jest.clearAllMocks();
  });

  afterAll(() => {
    server.close();
  });

  it('successfully registers a new seeker', async () => {
    const user = userEvent.setup();
    render(
      <MemoryRouter>
        <SeekerRegistration />
      </MemoryRouter>
    );

    // Fill form with valid data
    await user.type(screen.getByLabelText('first name'), 'Test');
    await user.type(screen.getByLabelText('last name'), 'User');
    await user.type(screen.getByLabelText('email'), 'test@example.com');
    await user.type(screen.getByLabelText('password'), 'Password123!');
    await user.type(screen.getByLabelText('confirm password'), 'Password123!');

    // Submit form
    await user.click(screen.getByRole('button', { name: /register/i }));

    // Check success message matches backend
    await waitFor(() => {
      expect(screen.getByText(/registration successful/i)).toBeInTheDocument();
    });
  });

  it('handles backend validation errors', async () => {
    const user = userEvent.setup();
    render(
      <MemoryRouter>
        <SeekerRegistration />
      </MemoryRouter>
    );

    // Submit with existing email
    await user.type(screen.getByLabelText('first name'), 'Test');
    await user.type(screen.getByLabelText('last name'), 'User');
    await user.type(screen.getByLabelText('email'), 'existing@example.com');
    await user.type(screen.getByLabelText('password'), 'Password123!');
    await user.type(screen.getByLabelText('confirm password'), 'Password123!');

    await user.click(screen.getByRole('button', { name: /register/i }));

    await waitFor(() => {
      expect(screen.getByText(/email already registered/i)).toBeInTheDocument();
    });
  });

  // 1. Test Loading State
  it('shows loading state during submission', async () => {
    const user = userEvent.setup();
    render(
      <MemoryRouter>
        <SeekerRegistration />
      </MemoryRouter>
    );

    await user.type(screen.getByLabelText('first name'), 'Test');
    await user.type(screen.getByLabelText('last name'), 'User');
    await user.type(screen.getByLabelText('email'), 'test@example.com');
    await user.type(screen.getByLabelText('password'), 'Password123!');
    await user.type(screen.getByLabelText('confirm password'), 'Password123!');

    await user.click(screen.getByRole('button', { name: /register/i }));
    expect(screen.getByRole('progressbar')).toBeInTheDocument();
  });

  // 2. Test Network Error Handling
  it('handles network errors gracefully', async () => {
    const user = userEvent.setup();
    
    // Set up the network error mock before rendering
    server.use(
      rest.post(`${API_BASE_URL}${ENDPOINTS.seekerRegister}`, async (req, res, ctx) => {
        return res(
          ctx.status(500),
          ctx.json({ message: 'Network error occurred' })
        );
      })
    );

    render(
      <MemoryRouter>
        <SeekerRegistration />
      </MemoryRouter>
    );

    await user.type(screen.getByLabelText('first name'), 'Test');
    await user.type(screen.getByLabelText('last name'), 'User');
    await user.type(screen.getByLabelText('email'), 'test@example.com');
    await user.type(screen.getByLabelText('password'), 'Password123!');
    await user.type(screen.getByLabelText('confirm password'), 'Password123!');

    await user.click(screen.getByRole('button', { name: /register/i }));

    // Use queryByText instead of getByText for more reliable error checking
    await waitFor(() => {
      const errorMessage = screen.queryByText(/network error occurred/i);
      expect(errorMessage).toBeInTheDocument();
    }, { timeout: 5000 });
  });

  // 3. Test Form Validation
  it('validates password requirements', async () => {
    const user = userEvent.setup();
    render(
      <MemoryRouter>
        <SeekerRegistration />
      </MemoryRouter>
    );

    // Type weak password and move focus out
    const passwordInput = screen.getByLabelText('password');
    await user.type(passwordInput, 'weak');
    await user.tab(); // Use user.tab() instead of fireEvent.blur

    // Wait for validation with increased timeout
    await waitFor(
      () => {
        const errorMessage = screen.queryByText(/password must be at least 8 characters/i);
        expect(errorMessage).toBeInTheDocument();
      },
      { timeout: 3000 }
    );
  });

  // 4. Test Navigation After Success
  it('navigates to login page after successful registration', async () => {
    const mockNavigate = jest.fn();
    jest.spyOn(require('react-router-dom'), 'useNavigate')
      .mockImplementation(() => mockNavigate);

    const user = userEvent.setup();
    render(
      <MemoryRouter>
        <SeekerRegistration />
      </MemoryRouter>
    );

    await user.type(screen.getByLabelText('first name'), 'Test');
    await user.type(screen.getByLabelText('last name'), 'User');
    await user.type(screen.getByLabelText('email'), 'test@example.com');
    await user.type(screen.getByLabelText('password'), 'Password123!');
    await user.type(screen.getByLabelText('confirm password'), 'Password123!');

    await user.click(screen.getByRole('button', { name: /register/i }));

    await waitFor(() => {
      expect(mockNavigate).toHaveBeenCalledWith('/login');
    }, { timeout: 5000 });
  });

  // 5. Test Form Field Interactions
  it('clears error messages when user corrects input', async () => {
    const user = userEvent.setup();
    render(
      <MemoryRouter>
        <SeekerRegistration />
      </MemoryRouter>
    );

    // Submit empty form first
    await user.click(screen.getByRole('button', { name: /register/i }));
    
    // Wait for the error to appear
    await waitFor(() => {
      expect(screen.getByText(/first name is required/i)).toBeInTheDocument();
    });

    // Fill in the field and trigger events
    const firstNameInput = screen.getByLabelText('first name');
    await user.clear(firstNameInput);
    await user.type(firstNameInput, 'Test');
    await user.tab(); // Move focus to trigger blur

    // Wait for the error to disappear
    await waitFor(
      () => {
        expect(screen.queryByText(/first name is required/i)).not.toBeInTheDocument();
      },
      { timeout: 3000 }
    );
  });

  // 6. Test Accessibility
  it('maintains focus management and keyboard navigation', async () => {
    const user = userEvent.setup();
    render(
      <MemoryRouter>
        <SeekerRegistration />
      </MemoryRouter>
    );

    // Get all form inputs in order
    const inputs = [
      screen.getByLabelText('first name'),
      screen.getByLabelText('last name'),
      screen.getByLabelText('email'),
      screen.getByLabelText('password'),
      screen.getByLabelText('confirm password')
    ];

    // Focus first input
    await user.click(inputs[0]);
    expect(document.activeElement).toBe(inputs[0]);

    // Test tab navigation
    await user.tab();
    await waitFor(() => {
      expect(document.activeElement).toBe(inputs[1]);
    });
  });
});