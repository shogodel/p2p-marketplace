import { createTheme } from '@mui/material/styles';
import '@fontsource/cinzel-decorative/400.css';
import '@fontsource/cinzel-decorative/700.css';
import '@fontsource/playfair-display/400.css';
import '@fontsource/playfair-display/600.css';

const theme = createTheme({
  palette: {
    mode: 'dark',
    primary: {
      main: '#D4AF37', // Gold
      light: '#F4CD69',
      dark: '#2C0A2F', // Deep Purple
      contrastText: '#0C1015',
    },
    secondary: {
      main: '#E5D0CC', // Light Rose
      light: '#3F4B61',
      dark: '#1A202C',
      contrastText: '#D4AF37',
    },
    background: {
      default: '#0A0A0A', // Near Black
      paper: '#1A1A1A', // Dark Grey
    },
    text: {
      primary: '#D4AF37',
      secondary: '#9BA5B7',
    },
    divider: 'rgba(212, 175, 55, 0.2)',
  },
  typography: {
    fontFamily: 'Marcellus, serif',
    h1: {
      fontFamily: 'Cinzel, serif',
      fontWeight: 700,
      letterSpacing: '0.2em',
      textTransform: 'uppercase',
    },
    h2: {
      fontFamily: 'Cinzel, serif',
      fontWeight: 700,
      letterSpacing: '0.02em',
    },
    h3: {
      fontFamily: "'Cinzel Decorative', cursive",
      fontWeight: 700,
      letterSpacing: '0.02em',
    },
    h4: {
      fontFamily: "'Cinzel', serif",
      fontWeight: 600,
    },
    h5: {
      fontFamily: "'Cinzel', serif",
      fontWeight: 600,
    },
    h6: {
      fontFamily: "'Cinzel', serif",
      fontWeight: 600,
    },
    button: {
      fontFamily: 'Marcellus, serif',
      fontWeight: 500,
      letterSpacing: '0.1em',
    },
  },
  components: {
    MuiButton: {
      styleOverrides: {
        root: {
          borderRadius: 0,
          textTransform: 'none',
          padding: '8px 24px',
        },
        contained: {
          background: 'linear-gradient(45deg, #D4AF37 30%, #F4CD69 90%)',
          boxShadow: '0 3px 5px 2px rgba(212, 175, 55, .3)',
          '&:hover': {
            background: 'linear-gradient(45deg, #B38B22 30%, #D4AF37 90%)',
          },
        },
        outlined: {
          borderColor: '#D4AF37',
          '&:hover': {
            borderColor: '#F4CD69',
            backgroundColor: 'rgba(212, 175, 55, 0.1)',
          },
        },
      },
    },
    MuiCard: {
      styleOverrides: {
        root: {
          backgroundColor: 'rgba(43, 52, 70, 0.95)',
          borderRadius: 0,
          border: '1px solid rgba(212, 175, 55, 0.2)',
        },
      },
    },
    MuiPaper: {
      styleOverrides: {
        root: {
          backgroundImage: 'none',
          borderRadius: 0,
        },
      },
    },
    MuiCssBaseline: {
      styleOverrides: `
        @font-face {
          font-family: 'Marcellus';
          font-style: normal;
          font-weight: 400;
          src: url(https://fonts.gstatic.com/s/marcellus/v8/wEO_EBrOk8hQLDvIAF8FUQ.woff2) format('woff2');
        }
      `,
    },
  },
  shape: {
    borderRadius: 0,
  },
});

export default theme;