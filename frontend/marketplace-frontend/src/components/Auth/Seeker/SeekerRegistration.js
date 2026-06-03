import React, { useState } from 'react';
import { Box, TextField, Button, Container, Typography, Alert, CircularProgress, LinearProgress, Checkbox, FormControlLabel, Link } from '@mui/material';
import { useNavigate } from 'react-router-dom';
import { API_BASE_URL, ENDPOINTS, API_CONFIG } from '../../../config/api';
import { calculatePasswordStrength } from '../../../utils/passwordStrength';
import { createRateLimiter } from '../../../utils/rateLimiter';
import { Link as RouterLink } from 'react-router-dom';

const SeekerRegistration = () => {
  const navigate = useNavigate();
  const [formData, setFormData] = useState({
    first_name: '',
    last_name: '',
    email: '',
    password: '',
    confirmPassword: ''
  });

  const [errors, setErrors] = useState({});
  const [serverError, setServerError] = useState('');
  const [success, setSuccess] = useState(false);
  const [loading, setLoading] = useState(false);
  const [passwordStrength, setPasswordStrength] = useState({ score: 0, label: '', color: 'error' });
  const [agreedToTerms, setAgreedToTerms] = useState(false);

  const rateLimiter = React.useMemo(() => createRateLimiter(), []);

  const validateForm = () => {
    const newErrors = {};
    if (!formData.first_name) newErrors.first_name = 'First name is required';
    if (!formData.last_name) newErrors.last_name = 'Last name is required';
    if (!formData.email) {
      newErrors.email = 'Email is required';
    } else if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(formData.email)) {
      newErrors.email = 'Invalid email format';
    }
    if (!formData.password) {
      newErrors.password = 'Password is required';
    } else if (formData.password.length < 8) {
      newErrors.password = 'Password must be at least 8 characters';
    } else if (!/(?=.*[A-Z])(?=.*[a-z])(?=.*[0-9])/.test(formData.password)) {
      newErrors.password = 'Password must include uppercase, lowercase, and numbers';
    }
    if (formData.password !== formData.confirmPassword) {
      newErrors.confirmPassword = 'Passwords do not match';
    }
    if (!agreedToTerms) {
      setServerError('Please accept the Terms and Privacy Policy');
      return false;
    }
    setErrors(newErrors);
    return Object.keys(newErrors).length === 0;
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    try {
      if (!validateForm()) return;

      // Simplified rate limiting check
      if (rateLimiter && typeof rateLimiter.tryRequest === 'function') {
        if (!rateLimiter.tryRequest()) {
          setServerError('Too many attempts. Please wait a moment before trying again.');
          return;
        }
      }

      const { confirmPassword, ...registrationData } = formData;
      const completeRegistrationData = {
        ...registrationData,
        role: 'seeker'
      };
      
      console.log('Sending registration data:', completeRegistrationData);

      setLoading(true);
      const response = await fetch(`${API_BASE_URL}${ENDPOINTS.seekerRegister}`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          ...API_CONFIG.headers
        },
        body: JSON.stringify(completeRegistrationData)
      });

      const responseData = await response.json();
      console.log('Registration response:', responseData);

      if (!response.ok) {
        throw new Error(responseData.message || 'Registration failed');
      }

      setSuccess(true);
      
      // Store user data and redirect
      if (responseData.userId) {
        sessionStorage.setItem('tempUserId', responseData.userId);
      }
      
      setTimeout(() => {
        navigate('/registration-success', { 
          state: { 
            message: 'Registration successful! Please check your email to verify your account.',
            email: formData.email 
          }
        });
      }, 2000);

    } catch (error) {
      console.error('Registration error:', error);
      setServerError(error.message || 'Registration failed. Please try again.');
    } finally {
      setLoading(false);
    }
  };

  const handleBlur = (field) => {
    const newErrors = { ...errors };
    
    switch (field) {
      case 'first_name':
        if (!formData.first_name.trim()) {
          newErrors.first_name = 'First name is required';
        } else {
          delete newErrors.first_name;
        }
        break;
      case 'password':
        if (formData.password) {
          if (formData.password.length < 8) {
            newErrors.password = 'Password must be at least 8 characters';
          } else if (!/(?=.*[A-Z])(?=.*[a-z])(?=.*[0-9])/.test(formData.password)) {
            newErrors.password = 'Password must include uppercase, lowercase, and numbers';
          } else {
            delete newErrors.password;
          }
        }
        break;
      default:
        break;
    }
    
    setErrors(newErrors);
  };

  return (
    <Container maxWidth="sm">
      <Box sx={{ mt: 8, display: 'flex', flexDirection: 'column', alignItems: 'center' }}>
        <Typography component="h1" variant="h4" gutterBottom>
          Register as Service Seeker
        </Typography>
        
        {serverError && (
          <Alert severity="error" sx={{ width: '100%', mb: 2 }}>
            {serverError}
          </Alert>
        )}

        {success && (
          <Alert severity="success" sx={{ width: '100%', mb: 2 }}>
            Registration successful
          </Alert>
        )}

        <Box component="form" onSubmit={handleSubmit} sx={{ width: '100%' }}>
          <TextField
            margin="normal" 
            required
            fullWidth
            id="first_name"
            label="First Name"
            name="first_name"
            autoFocus
            tabIndex={1}
            value={formData.first_name}
            onChange={(e) => {
              const value = e.target.value;
              setFormData(prev => ({ ...prev, first_name: value }));
              if (value.trim()) {
                setErrors(prev => {
                  const newErrors = { ...prev };
                  delete newErrors.first_name;
                  return newErrors;
                });
              }
            }}
            error={!!errors.first_name}
            helperText={errors.first_name}
            inputProps={{
              'aria-label': 'first name'
            }}
            onBlur={() => handleBlur('first_name')}
          />
          <TextField
            margin="normal"
            required
            fullWidth
            id="last_name"
            label="Last Name"
            name="last_name"
            tabIndex={2}
            value={formData.last_name}
            onChange={(e) => setFormData({ ...formData, last_name: e.target.value })}
            error={!!errors.last_name}
            helperText={errors.last_name}
            inputProps={{
              'aria-label': 'last name'
            }}
          />
          <TextField
            margin="normal"
            required
            fullWidth
            id="email"
            label="Email"
            name="email"
            type="email"
            value={formData.email}
            onChange={(e) => setFormData({ ...formData, email: e.target.value })}
            error={!!errors.email}
            helperText={errors.email}
            inputProps={{
              'aria-label': 'email'
            }}
          />
          <TextField
            margin="normal"
            required
            fullWidth
            id="password"
            label="Password"
            name="password"
            type="password"
            value={formData.password}
            onChange={(e) => {
              const newPassword = e.target.value;
              setFormData(prev => ({ ...prev, password: newPassword }));
              setPasswordStrength(calculatePasswordStrength(newPassword));
            }}
            error={!!errors.password}
            helperText={errors.password}
            inputProps={{
              'aria-label': 'password'
            }}
            onBlur={() => handleBlur('password')}
          />
          <Box sx={{ mt: 1, mb: 2 }}>
            <LinearProgress 
              variant="determinate" 
              value={(passwordStrength.score / 5) * 100}
              color={passwordStrength.color}
              sx={{ height: 8, borderRadius: 4 }}
            />
            <Typography variant="caption" color={`${passwordStrength.color}.main`}>
              Password Strength: {passwordStrength.label}
            </Typography>
            <Typography variant="caption" display="block" sx={{ mt: 1 }}>
              Password must contain:
              • At least 8 characters
              • Upper & lowercase letters
              • Numbers
              • Special characters
            </Typography>
          </Box>
          <TextField
            margin="normal"
            required
            fullWidth
            id="confirmPassword"
            label="Confirm Password"
            name="confirmPassword"
            type="password"
            value={formData.confirmPassword}
            onChange={(e) => setFormData({ ...formData, confirmPassword: e.target.value })}
            error={!!errors.confirmPassword}
            helperText={errors.confirmPassword}
            inputProps={{
              'aria-label': 'confirm password'
            }}
          />
          <FormControlLabel
            control={
              <Checkbox
                checked={agreedToTerms}
                onChange={(e) => setAgreedToTerms(e.target.checked)}
                color="primary"
              />
            }
            label={
              <Typography variant="body2">
                I agree to the{' '}
                <Link component={RouterLink} to="/terms" target="_blank">
                  Terms of Service
                </Link>
                {' '}and{' '}
                <Link component={RouterLink} to="/privacy" target="_blank">
                  Privacy Policy
                </Link>
              </Typography>
            }
          />
          <Button
            type="submit"
            fullWidth
            variant="contained"
            sx={{ mt: 3, mb: 2 }}
            disabled={loading}
          >
            {loading ? <CircularProgress size={24} /> : 'Register'}
          </Button>
        </Box>
      </Box>
    </Container>
  );
};

export default SeekerRegistration;