import React from 'react';
import { BrowserRouter as Router, Routes, Route } from 'react-router-dom';
import { CssBaseline } from '@mui/material';
import Layout from './components/Layout/Layout';
import Home from './components/Home/Home';
import Login from './components/Auth/Login';
import SeekerRegistration from './components/Auth/Seeker/SeekerRegistration';
import ProviderRegistration from './components/Auth/Provider/ProviderRegistration';
import RegistrationChoice from './components/Auth/RegistrationChoice';
import ServiceList from './components/Services/components/ServiceList';
import TermsOfService from './components/Legal/TermsOfService';
import PrivacyPolicy from './components/Legal/PrivacyPolicy';
import EmailVerification from './components/Auth/EmailVerification';
import RegistrationSuccess from './components/Auth/RegistrationSuccess';

function App() {
  return (
    <Router>
      <CssBaseline />
      <Routes>
        <Route path="/" element={<Layout />}>
          <Route index element={<Home />} />
          <Route path="/register" element={<RegistrationChoice />} />
          <Route path="/register/seeker" element={<SeekerRegistration />} />
          <Route path="/register/provider" element={<ProviderRegistration />} />
          <Route path="/login" element={<Login />} />
          <Route path="/services" element={<ServiceList />} />
          <Route path="/terms" element={<TermsOfService />} />
          <Route path="/privacy" element={<PrivacyPolicy />} />
          <Route path="/verify-email/:token" element={<EmailVerification />} />
          <Route path="/registration-success" element={<RegistrationSuccess />} />
        </Route>
      </Routes>
    </Router>
  );
}

export default App;
