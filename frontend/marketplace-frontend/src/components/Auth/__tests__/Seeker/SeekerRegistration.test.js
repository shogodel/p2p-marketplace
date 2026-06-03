import React from 'react';
import { render, screen, fireEvent, waitFor } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { MemoryRouter } from 'react-router-dom';
import '@testing-library/jest-dom';
import { server } from '../../../../test/mocks/server';
import SeekerRegistration from '../../Seeker/SeekerRegistration';

const renderComponent = () => {
  render(
    <MemoryRouter>
      <SeekerRegistration />
    </MemoryRouter>
  );
};

describe('SeekerRegistration Component', () => {
  beforeAll(() => server.listen());
  afterEach(() => server.resetHandlers());
  afterAll(() => server.close());

  it('renders seeker registration form', () => {
    renderComponent();
    expect(screen.getByRole('heading', { name: /register as service seeker/i })).toBeInTheDocument();
    expect(screen.getByLabelText('first name')).toBeInTheDocument();
    expect(screen.getByLabelText('last name')).toBeInTheDocument();
    expect(screen.getByLabelText('email')).toBeInTheDocument();
    expect(screen.getByLabelText('password')).toBeInTheDocument();
    expect(screen.getByLabelText('confirm password')).toBeInTheDocument();
  });

  it('validates empty form submission', async () => {
    renderComponent();
    fireEvent.click(screen.getByRole('button', { name: /register/i }));

    await waitFor(() => {
      expect(screen.getByText(/first name is required/i)).toBeInTheDocument();
      expect(screen.getByText(/last name is required/i)).toBeInTheDocument();
      expect(screen.getByText(/email is required/i)).toBeInTheDocument();
      expect(screen.getByText(/password is required/i)).toBeInTheDocument();
    });
  });

  it('handles successful registration', async () => {
    const user = userEvent.setup();
    renderComponent();
    
    await user.type(screen.getByLabelText('first name'), 'John');
    await user.type(screen.getByLabelText('last name'), 'Doe');
    await user.type(screen.getByLabelText('email'), 'john@example.com');
    await user.type(screen.getByLabelText('password'), 'Password123!');
    await user.type(screen.getByLabelText('confirm password'), 'Password123!');

    await user.click(screen.getByRole('button', { name: /register/i }));

    await waitFor(() => {
      expect(screen.getByText(/registration successful/i)).toBeInTheDocument();
    });
  });
});