export const API_BASE_URL = process.env.REACT_APP_API_URL || 'http://localhost:5000/api';

export const API_VERSION = 'v1';

export const ENDPOINTS = {
  // Auth endpoints
  seekerRegister: '/auth/register/seeker',
  login: '/auth/login',
  logout: '/auth/logout',
  verifyEmail: '/auth/verify-email',
  checkEmailStatus: '/auth/check-email-status'
};

export const API_CONFIG = {
  timeout: 5000,
  headers: {
    'Content-Type': 'application/json',
    'Accept': 'application/json'
  }
};

export const handleResponse = async (response) => {
  if (!response.ok) {
    const error = await response.json();
    throw new Error(error.message || 'Request failed');
  }
  return response.json();
};

export const createApiUrl = (endpoint) => {
  return `${API_BASE_URL}/${API_VERSION}${endpoint}`;
};