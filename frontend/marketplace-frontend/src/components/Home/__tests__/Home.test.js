import React from 'react';
import { screen } from '@testing-library/react';
import { renderWithProviders } from '../../../test/utils/test-utils';
import Home from '../Home';

describe('Home Component', () => {
  it('renders welcome message', () => {
    renderWithProviders(<Home />);
    
    expect(screen.getByText("Oracle's Bazaar")).toBeInTheDocument();
    expect(
      screen.getByText(/Where Ancient Wisdom Meets Modern Guidance/i)
    ).toBeInTheDocument();
  });

  it('displays call-to-action buttons', () => {
    renderWithProviders(<Home />);
    
    expect(
      screen.getByRole('button', { name: /seek divine guidance/i })
    ).toBeInTheDocument();
    expect(
      screen.getByRole('button', { name: /share your wisdom/i })
    ).toBeInTheDocument();
  });
});