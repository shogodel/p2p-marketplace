import React, { useState } from 'react';
import { 
  AppBar, 
  Toolbar, 
  Typography, 
  Button, 
  IconButton, 
  Menu, 
  MenuItem, 
  Box 
} from '@mui/material';
import { Menu as MenuIcon, AccountCircle } from '@mui/icons-material';
import { useNavigate } from 'react-router-dom';
import { useAuth } from '../../context/AuthContext';

function NavMenu() {
  const navigate = useNavigate();
  const { user, logout } = useAuth();
  const [anchorEl, setAnchorEl] = useState(null);
  const [mobileMenuAnchor, setMobileMenuAnchor] = useState(null);

  const handleMenu = (event) => setAnchorEl(event.currentTarget);
  const handleMobileMenu = (event) => setMobileMenuAnchor(event.currentTarget);
  const handleClose = () => {
    setAnchorEl(null);
    setMobileMenuAnchor(null);
  };

  return (
    <AppBar position="fixed" sx={{ bgcolor: 'rgba(26, 15, 31, 0.95)', backdropFilter: 'blur(10px)' }}>
      <Toolbar>
        <Typography
          variant="h6"
          component="div"
          sx={{ 
            flexGrow: 1, 
            fontFamily: "'Cinzel Decorative', cursive",
            color: '#C7A94A',
            cursor: 'pointer' 
          }}
          onClick={() => navigate('/')}
        >
          0cult
        </Typography>

        {/* Desktop Menu */}
        <Box sx={{ display: { xs: 'none', md: 'flex' }, gap: 2 }}>
          <Button 
            color="inherit" 
            onClick={() => navigate('/services')}
            sx={{ color: '#E5D0CC' }}
          >
            Services
          </Button>
          {user ? (
            <>
              <Button 
                color="inherit" 
                onClick={handleMenu}
                sx={{ color: '#E5D0CC' }}
                startIcon={<AccountCircle />}
              >
                Profile
              </Button>
              <Menu
                anchorEl={anchorEl}
                open={Boolean(anchorEl)}
                onClose={handleClose}
              >
                <MenuItem onClick={() => { handleClose(); navigate('/profile'); }}>
                  My Profile
                </MenuItem>
                <MenuItem onClick={() => { handleClose(); navigate('/services/my'); }}>
                  My Services
                </MenuItem>
                <MenuItem onClick={() => { handleClose(); logout(); }}>
                  Logout
                </MenuItem>
              </Menu>
            </>
          ) : (
            <>
              <Button 
                color="inherit" 
                onClick={() => navigate('/login')}
                sx={{ color: '#E5D0CC' }}
              >
                Login
              </Button>
              <Button 
                variant="contained"
                onClick={() => navigate('/register')}
                sx={{ 
                  bgcolor: '#C7A94A',
                  color: '#1A0F1F',
                  '&:hover': { bgcolor: '#8B7335' }
                }}
              >
                Sign Up
              </Button>
            </>
          )}
        </Box>

        {/* Mobile Menu */}
        <Box sx={{ display: { xs: 'flex', md: 'none' } }}>
          <IconButton
            size="large"
            onClick={handleMobileMenu}
            sx={{ color: '#E5D0CC' }}
          >
            <MenuIcon />
          </IconButton>
          <Menu
            anchorEl={mobileMenuAnchor}
            open={Boolean(mobileMenuAnchor)}
            onClose={handleClose}
            sx={{
              display: { xs: 'block', md: 'none' },
              '& .MuiPaper-root': {
                bgcolor: 'rgba(26, 15, 31, 0.95)',
                backdropFilter: 'blur(10px)',
                border: '1px solid rgba(199, 169, 74, 0.2)'
              }
            }}
          >
            <MenuItem onClick={() => { handleClose(); navigate('/services'); }}>
              <Typography sx={{ color: '#E5D0CC' }}>Services</Typography>
            </MenuItem>
            {user ? (
              <>
                <MenuItem onClick={() => { handleClose(); navigate('/profile'); }}>
                  <Typography sx={{ color: '#E5D0CC' }}>My Profile</Typography>
                </MenuItem>
                <MenuItem onClick={() => { handleClose(); navigate('/services/my'); }}>
                  <Typography sx={{ color: '#E5D0CC' }}>My Services</Typography>
                </MenuItem>
                <MenuItem onClick={() => { handleClose(); logout(); }}>
                  <Typography sx={{ color: '#E5D0CC' }}>Logout</Typography>
                </MenuItem>
              </>
            ) : (
              <>
                <MenuItem onClick={() => { handleClose(); navigate('/login'); }}>
                  <Typography sx={{ color: '#E5D0CC' }}>Login</Typography>
                </MenuItem>
                <MenuItem 
                  onClick={() => { handleClose(); navigate('/register'); }}
                  sx={{ 
                    '&:hover': { bgcolor: 'rgba(199, 169, 74, 0.1)' }
                  }}
                >
                  <Typography sx={{ color: '#C7A94A' }}>Sign Up</Typography>
                </MenuItem>
              </>
            )}
          </Menu>
        </Box>
      </Toolbar>
    </AppBar>
  );
}

export default NavMenu;