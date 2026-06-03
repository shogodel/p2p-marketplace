module.exports = {
  testEnvironment: 'jsdom',
  setupFilesAfterEnv: ['<rootDir>/src/test/setup/jest.setup.js'],
  
  // Module mapping
  moduleNameMapper: {
    '\\.(css|less|scss|sass)$': 'identity-obj-proxy',
    '^@/(.*)$': '<rootDir>/src/$1'
  },
  
  // Test patterns
  testMatch: [
    '<rootDir>/src/**/__tests__/**/*.{js,jsx}',
    '<rootDir>/src/**/*.{spec,test}.{js,jsx}'
  ],
  
  // Coverage configuration
  collectCoverageFrom: [
    'src/**/*.{js,jsx}',
    '!src/**/*.d.ts',
    '!src/test/**',
    '!src/**/index.{js,jsx}',
    '!src/reportWebVitals.js',
  ],
  
  // Performance settings
  testTimeout: 10000,
  maxWorkers: '50%',
  
  // Watch plugins
  watchPlugins: [
    'jest-watch-typeahead/filename',
    'jest-watch-typeahead/testname'
  ],
  
  // Error handling
  verbose: true,
  testEnvironmentOptions: {
    url: 'http://localhost'
  },
  
  // Transform settings
  transform: {
    '^.+\\.(js|jsx)$': 'babel-jest'
  },
  
  // Clear mocks automatically
  clearMocks: true,
  resetMocks: false,
  restoreMocks: false
};