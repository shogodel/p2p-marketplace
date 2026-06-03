import React from 'react';
import { Box, Typography, Button, Container, Grid, Paper } from '@mui/material';
import { useNavigate } from 'react-router-dom';
import { useAuth } from '../../context/AuthContext';
import { 
  Visibility as EyeOfHorus,
  Psychology as AnkhSymbol,
  Security as PyramidIcon
} from '@mui/icons-material';
import { CATEGORIES } from '../../utils/categories';

function Home() {
  const navigate = useNavigate();
  const { user } = useAuth();

  const features = [
    {
      icon: <EyeOfHorus sx={{ fontSize: 40, color: '#C7A94A' }} />,
      title: 'Expert Practitioners',
      description: 'Connect with verified mystics, healers, and spiritual guides'
    },
    {
      icon: <PyramidIcon sx={{ fontSize: 40, color: '#C7A94A' }} />,
      title: 'Secure Sessions',
      description: 'Experience safe and confidential spiritual consultations'
    },
    {
      icon: <AnkhSymbol sx={{ fontSize: 40, color: '#C7A94A' }} />,
      title: 'Personalized Guidance',
      description: 'Receive tailored spiritual advice for your unique journey'
    }
  ];

  return (
    <Box sx={{ 
      bgcolor: 'background.default',
      color: 'text.secondary',
      backgroundImage: `url('/hieroglyphs-pattern.png')`,
      backgroundBlend: 'soft-light',
      backgroundSize: '200px'
    }}>
      {/* Hero Section with Pyramid Backdrop */}
      <Box 
        sx={{ 
          py: { xs: 12, md: 20 },
          textAlign: 'center',
          position: 'relative',
          background: 'linear-gradient(to bottom, rgba(12, 16, 21, 0.9), rgba(12, 16, 21, 0.7))',
          '&::before': {
            content: '""',
            position: 'absolute',
            top: 0,
            left: 0,
            right: 0,
            bottom: 0,
            backgroundImage: 'url("/pyramid-backdrop.jpg")',
            backgroundSize: 'cover',
            backgroundPosition: 'center',
            zIndex: -1,
            opacity: 0.3
          }
        }}
      >
        <Container maxWidth="md">
          {/* Egyptian-style decorative border */}
          <Box 
            sx={{ 
              border: '2px solid',
              borderImage: 'linear-gradient(45deg, #D4AF37, transparent 30%) 1',
              p: 4
            }}
          >
            <Typography 
              variant="h1" 
              sx={{ 
                fontSize: { xs: '2.5rem', md: '4.5rem' },
                color: 'primary.main',
                mb: 3,
                textShadow: '2px 2px 4px rgba(0,0,0,0.5)',
                '&::after': {
                  content: '""',
                  display: 'block',
                  width: '100px',
                  height: '4px',
                  background: 'linear-gradient(to right, #D4AF37, transparent)',
                  margin: '20px auto'
                }
              }}
            >
              0cult
            </Typography>
            <Typography 
              variant="h5" 
              sx={{ 
                mb: 6,
                color: 'text.secondary',
                fontFamily: 'Marcellus, serif',
                letterSpacing: '0.1em'
              }}
            >
              Where Ancient Wisdom Meets Modern Guidance
            </Typography>

            {/* Authentication Buttons */}
            {!user ? (
              <Box sx={{ 
                display: 'flex', 
                gap: 3, 
                justifyContent: 'center',
                flexWrap: 'wrap'
              }}>
                <Button
                  variant="contained"
                  onClick={() => navigate('/register/seeker')}
                  sx={{
                    bgcolor: 'primary.main',
                    color: 'secondary.dark',
                    px: 4,
                    py: 1.5,
                    fontSize: '1.1rem',
                    borderRadius: 0,
                    border: '1px solid',
                    borderImage: 'linear-gradient(45deg, #D4AF37, transparent) 1',
                    transition: 'all 0.3s ease',
                    '&:hover': {
                      bgcolor: 'primary.light',
                      transform: 'translateY(-2px)'
                    }
                  }}
                >
                  Seek Divine Guidance
                </Button>
                <Button
                  variant="outlined"
                  onClick={() => navigate('/register/provider')}
                  sx={{
                    color: 'primary.main',
                    borderColor: 'primary.main',
                    px: 4,
                    py: 1.5,
                    fontSize: '1.1rem',
                    borderRadius: 0,
                    '&:hover': {
                      borderColor: 'primary.light',
                      bgcolor: 'rgba(212, 175, 55, 0.1)'
                    }
                  }}
                >
                  Share Your Wisdom
                </Button>
              </Box>
            ) : (
              <Button
                variant="contained"
                onClick={() => navigate('/services')}
                sx={{
                  bgcolor: '#C7A94A',
                  px: 6,
                  py: 2,
                  fontSize: '1.2rem',
                  '&:hover': {
                    bgcolor: '#8B7335'
                  }
                }}
              >
                Explore Services
              </Button>
            )}
          </Box>
        </Container>
      </Box>

      {/* Features Section with Hieroglyph-inspired Cards */}
      <Box sx={{ 
        py: 10, 
        bgcolor: 'background.paper',
        borderTop: '1px solid',
        borderImage: 'linear-gradient(to right, transparent, #D4AF37, transparent) 1'
      }}>
        <Container>
          <Typography 
            variant="h3" 
            sx={{ 
              textAlign: 'center', 
              mb: 8,
              color: '#C7A94A',
              fontWeight: 'medium'
            }}
          >
            Why Choose Us
          </Typography>
          <Grid container spacing={4}>
            {features.map((feature, index) => (
              <Grid item xs={12} md={4} key={index}>
                <Paper
                  elevation={0}
                  sx={{
                    p: 4,
                    height: '100%',
                    bgcolor: 'rgba(44, 10, 47, 0.7)',
                    border: '1px solid rgba(199, 169, 74, 0.2)',
                    transition: 'transform 0.3s ease-in-out',
                    '&:hover': {
                      transform: 'translateY(-8px)',
                      boxShadow: '0 4px 20px rgba(199, 169, 74, 0.2)'
                    }
                  }}
                >
                  <Box sx={{ textAlign: 'center', mb: 3 }}>
                    {feature.icon}
                  </Box>
                  <Typography 
                    variant="h5" 
                    sx={{ 
                      textAlign: 'center', 
                      color: '#C7A94A', 
                      mb: 2,
                      fontWeight: 'medium'
                    }}
                  >
                    {feature.title}
                  </Typography>
                  <Typography 
                    sx={{ 
                      textAlign: 'center',
                      color: '#E5D0CC',
                      opacity: 0.9
                    }}
                  >
                    {feature.description}
                  </Typography>
                </Paper>
              </Grid>
            ))}
          </Grid>
        </Container>
      </Box>

      {/* Categories Section */}
      <Box sx={{ py: 10, bgcolor: 'rgba(26, 15, 31, 0.95)' }}>
        <Container>
          <Typography 
            variant="h3" 
            sx={{ 
              textAlign: 'center', 
              mb: 8,
              color: '#C7A94A',
              fontWeight: 'medium',
              '&::after': {
                content: '""',
                display: 'block',
                width: '100px',
                height: '4px',
                background: 'linear-gradient(to right, #D4AF37, transparent)',
                margin: '20px auto'
              }
            }}
          >
            Mystical Services
          </Typography>
          <Grid container spacing={4}>
            {Object.entries(CATEGORIES).map(([category, subcategories]) => (
              <Grid item xs={12} sm={6} md={4} key={category}>
                <Paper
                  elevation={0}
                  sx={{
                    p: 4,
                    height: '100%',
                    bgcolor: 'rgba(44, 10, 47, 0.7)',
                    border: '1px solid rgba(199, 169, 74, 0.2)',
                    transition: 'all 0.3s ease-in-out',
                    position: 'relative',
                    overflow: 'hidden',
                    '&:hover': {
                      transform: 'translateY(-8px)',
                      '& .subcategories': {
                        opacity: 1,
                        transform: 'translateY(0)'
                      },
                      '& .category-title': {
                        transform: 'translateY(-8px)'
                      }
                    }
                  }}
                >
                  <Box 
                    className="category-title"
                    sx={{ 
                      transition: 'all 0.3s ease',
                      textAlign: 'center'
                    }}
                  >
                    <Typography 
                      variant="h5" 
                      sx={{ 
                        color: '#C7A94A',
                        mb: 2,
                        fontFamily: 'Cinzel, serif'
                      }}
                    >
                      {category}
                    </Typography>
                  </Box>
                  
                  <Box 
                    className="subcategories"
                    sx={{
                      opacity: 0,
                      transform: 'translateY(20px)',
                      transition: 'all 0.3s ease',
                      mt: 2
                    }}
                  >
                    <Box 
                      component="ul" 
                      sx={{ 
                        listStyle: 'none',
                        p: 0,
                        m: 0
                      }}
                    >
                      {subcategories.slice(0, 4).map((sub) => (
                        <Box
                          component="li"
                          key={sub}
                          sx={{
                            color: '#E5D0CC',
                            mb: 1,
                            fontSize: '0.9rem',
                            opacity: 0.9,
                            cursor: 'pointer',
                            '&:hover': {
                              color: '#C7A94A'
                            }
                          }}
                          onClick={() => navigate(`/services?category=${encodeURIComponent(category)}&subcategory=${encodeURIComponent(sub)}`)}
                        >
                          {sub}
                        </Box>
                      ))}
                    </Box>
                    <Button
                      variant="text"
                      sx={{
                        color: '#C7A94A',
                        mt: 2,
                        fontSize: '0.8rem',
                        '&:hover': {
                          bgcolor: 'rgba(199, 169, 74, 0.1)'
                        }
                      }}
                      onClick={() => navigate(`/services?category=${encodeURIComponent(category)}`)}
                    >
                      View All {category} Services →
                    </Button>
                  </Box>
                </Paper>
              </Grid>
            ))}
          </Grid>
        </Container>
      </Box>
    </Box>
  );
}

export default Home;