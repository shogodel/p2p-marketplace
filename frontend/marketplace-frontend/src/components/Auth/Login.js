import React, { useState } from 'react';
import { 
    Box, 
    TextField, 
    Button, 
    Typography, 
    CircularProgress,
    styled 
} from '@mui/material';
import { useNavigate } from 'react-router-dom';
import { useAuth } from '../../context/AuthContext';

const LoginContainer = styled(Box)(({ theme }) => ({
    minHeight: '100vh',
    display: 'flex',
    alignItems: 'center',
    justifyContent: 'center',
    background: 'linear-gradient(45deg, #0D0221 0%, #241734 50%, #1A0F2E 100%)',
    animation: 'gradientShift 15s ease infinite',
    position: 'relative',
    overflow: 'hidden',
    '&::before': {
        content: '""',
        position: 'absolute',
        top: 0,
        left: 0,
        right: 0,
        bottom: 0,
        background: 'url("/mystical-symbols.png")',
        opacity: 0.05,
        animation: 'float 20s linear infinite'
    }
}));

const CrystalForm = styled(Box)(({ theme }) => ({
    padding: theme.spacing(4),
    background: 'rgba(255, 255, 255, 0.05)',
    backdropFilter: 'blur(10px)',
    borderRadius: '20px',
    border: '1px solid rgba(199, 169, 74, 0.3)',
    boxShadow: '0 0 30px rgba(199, 169, 74, 0.15)',
    maxWidth: '400px',
    width: '90%',
    position: 'relative',
    '&::before': {
        content: '""',
        position: 'absolute',
        top: -2,
        left: -2,
        right: -2,
        bottom: -2,
        background: 'linear-gradient(45deg, #C7A94A, #8B7335)',
        borderRadius: '22px',
        opacity: 0.3,
        zIndex: -1
    }
}));

const MysticalInput = styled(TextField)(({ theme }) => ({
    '& .MuiOutlinedInput-root': {
        color: '#E5D0CC',
        '& fieldset': {
            borderColor: 'rgba(199, 169, 74, 0.3)',
        },
        '&:hover fieldset': {
            borderColor: 'rgba(199, 169, 74, 0.5)',
        },
        '&.Mui-focused fieldset': {
            borderColor: '#C7A94A',
        }
    },
    '& .MuiInputLabel-root': {
        color: '#C7A94A'
    }
}));

const GlowingButton = styled(Button)(({ theme }) => ({
    background: 'linear-gradient(45deg, #C7A94A 30%, #8B7335 90%)',
    border: 0,
    borderRadius: '25px',
    color: '#1A0F2E',
    padding: '12px 30px',
    boxShadow: '0 3px 15px rgba(199, 169, 74, 0.3)',
    transition: 'all 0.3s ease',
    '&:hover': {
        boxShadow: '0 5px 20px rgba(199, 169, 74, 0.5)',
        transform: 'translateY(-2px)'
    }
}));

function Login() {
    const navigate = useNavigate();
    const { login } = useAuth();
    const [loading, setLoading] = useState(false);
    const [error, setError] = useState('');
    const [formData, setFormData] = useState({
        email: '',
        password: ''
    });

    const handleSubmit = async (e) => {
        e.preventDefault();
        setLoading(true);
        setError('');
        
        try {
            await login(formData.email, formData.password);
            navigate('/');
        } catch (err) {
            setError('Invalid credentials');
        } finally {
            setLoading(false);
        }
    };

    return (
        <LoginContainer>
            <CrystalForm component="form" onSubmit={handleSubmit}>
                <Typography 
                    variant="h4" 
                    sx={{ 
                        color: '#E5D0CC',
                        textAlign: 'center',
                        mb: 4,
                        textShadow: '0 0 10px rgba(199, 169, 74, 0.3)'
                    }}
                >
                    Enter the Realm
                </Typography>

                <MysticalInput
                    fullWidth
                    label="Email"
                    margin="normal"
                    value={formData.email}
                    onChange={(e) => setFormData({...formData, email: e.target.value})}
                />

                <MysticalInput
                    fullWidth
                    label="Password"
                    type="password"
                    margin="normal"
                    value={formData.password}
                    onChange={(e) => setFormData({...formData, password: e.target.value})}
                />

                {error && (
                    <Typography 
                        color="error" 
                        sx={{ 
                            mt: 2,
                            textAlign: 'center',
                            color: '#ff6b6b'
                        }}
                    >
                        {error}
                    </Typography>
                )}

                <GlowingButton
                    fullWidth
                    type="submit"
                    disabled={loading}
                    sx={{ mt: 4 }}
                >
                    {loading ? (
                        <CircularProgress size={24} sx={{ color: '#1A0F2E' }} />
                    ) : (
                        'Journey Forth'
                    )}
                </GlowingButton>
            </CrystalForm>
        </LoginContainer>
    );
}

export default Login;