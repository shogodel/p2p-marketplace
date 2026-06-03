export const createRateLimiter = (maxAttempts = 3, timeWindow = 60000) => {
  let attempts = 0;
  let lastReset = Date.now();

  return {
    tryRequest: () => {
      const now = Date.now();
      
      // Reset counter if time window has passed
      if (now - lastReset > timeWindow) {
        attempts = 0;
        lastReset = now;
      }

      // Check if limit exceeded
      if (attempts >= maxAttempts) {
        return false;
      }

      attempts++;
      return true;
    },
    reset: () => {
      attempts = 0;
      lastReset = Date.now();
    }
  };
};