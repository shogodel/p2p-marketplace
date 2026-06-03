import React from 'react';
import { render, screen, within, waitFor } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { MemoryRouter } from 'react-router-dom';
import { ThemeProvider } from '@mui/material/styles';
import { AuthProvider } from '../../context/AuthContext';
import theme from '../../theme';

export function renderWithProviders(ui, { route = '/' } = {}) {
  return render(
    <MemoryRouter initialEntries={[route]}>
      <AuthProvider>
        <ThemeProvider theme={theme}>
          {ui}
        </ThemeProvider>
      </AuthProvider>
    </MemoryRouter>
  );
}

// Custom matchers
expect.extend({
  async toShowValidationError(received, expectedError) {
    let error;
    try {
      error = await screen.findByText(expectedError, {}, { timeout: 2000 });
    } catch (e) {
      return {
        pass: false,
        message: () => `Expected to find validation error: ${expectedError}`
      };
    }
    return {
      pass: true,
      message: () => `Found validation error as expected: ${expectedError}`
    };
  },

  async toBeSuccessful(received) {
    try {
      await screen.findByText(/successful/i, {}, { timeout: 2000 });
      return {
        pass: true,
        message: () => 'Operation was successful'
      };
    } catch (e) {
      return {
        pass: false,
        message: () => 'Operation was not successful'
      };
    }
  }
});

export * from '@testing-library/react';