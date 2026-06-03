import React from 'react';
import { screen, waitFor } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { renderWithProviders } from '../../../test/utils/test-utils';
import ProfilePage from '../ProfilePage';
import axios from 'axios';

jest.mock('axios');

const mockUser = {
  id: '123',
  username: 'TestUser',
  role: 'PROVIDER'
};

const mockProfileData = {
  username: 'TestUser',
  avatar_url: 'test.jpg',
  role: 'PROVIDER',
  services: [],
  reviews: []
};

describe('ProfilePage', () => {
  beforeEach(() => {
    axios.get.mockResolvedValue({ data: mockProfileData });
  });

  afterEach(() => {
    jest.clearAllMocks();
  });

  it('renders profile information', async () => {
    renderWithProviders(<ProfilePage />, {
      authValue: {
        user: mockUser,
        loading: false,
        error: null
      }
    });

    await waitFor(() => {
      expect(screen.getByText('TestUser')).toBeInTheDocument();
      expect(screen.getByText('Mystical Practitioner')).toBeInTheDocument();
    });

    expect(axios.get).toHaveBeenCalledWith('/api/users/123/profile');
  });

  it('shows and interacts with tabs', async () => {
    renderWithProviders(<ProfilePage />, {
      authValue: {
        user: mockUser,
        loading: false,
        error: null
      }
    });

    // Wait for the profile data to load
    await waitFor(() => {
      expect(screen.getByText('TestUser')).toBeInTheDocument();
    });

    // Find all tab elements
    const servicesTab = screen.getByRole('tab', { name: /services/i });
    const reviewsTab = screen.getByRole('tab', { name: /reviews/i });
    const settingsTab = screen.getByRole('tab', { name: /settings/i });

    // Check if tabs are present
    expect(servicesTab).toBeInTheDocument();
    expect(reviewsTab).toBeInTheDocument();
    expect(settingsTab).toBeInTheDocument();

    // Test tab interaction
    await userEvent.click(reviewsTab);
    expect(reviewsTab).toHaveAttribute('aria-selected', 'true');

    await userEvent.click(settingsTab);
    expect(settingsTab).toHaveAttribute('aria-selected', 'true');
  });

  it('handles loading state', () => {
    renderWithProviders(<ProfilePage />, {
      authValue: {
        user: mockUser,
        loading: true,
        error: null
      }
    });

    expect(screen.getByRole('progressbar')).toBeInTheDocument();
  });

  it('handles error state', async () => {
    const errorMessage = 'Failed to fetch profile';
    axios.get.mockRejectedValueOnce(new Error(errorMessage));

    renderWithProviders(<ProfilePage />, {
      authValue: {
        user: mockUser,
        loading: false,
        error: null
      }
    });

    await waitFor(() => {
      expect(screen.getByText(/error loading profile/i)).toBeInTheDocument();
    });
  });
});