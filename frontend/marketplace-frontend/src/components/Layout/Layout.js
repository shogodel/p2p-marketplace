import React from 'react';
import { Box } from '@mui/material';
import { Outlet } from 'react-router-dom';
import NavMenu from './NavMenu';
import Footer from './Footer';

const Layout = () => {
  return (
    <Box sx={{ minHeight: '100vh', display: 'flex', flexDirection: 'column' }}>
      <NavMenu />
      <Box component="main" sx={{ flexGrow: 1, mt: 8 }}>
        <Outlet />
      </Box>
      <Footer />
    </Box>
  );
};

export default Layout;