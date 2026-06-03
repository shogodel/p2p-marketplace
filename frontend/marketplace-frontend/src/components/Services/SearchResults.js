import React, { useState, useEffect } from 'react';
import { 
    Box, 
    Grid, 
    CircularProgress, 
    Alert,
    Pagination,
    styled
} from '@mui/material';
import SearchBar from './SearchBar';
import ServiceCard from './ServiceCard';

const MysticalContainer = styled(Box)(({ theme }) => ({
    background: 'linear-gradient(135deg, #1a0f2e 0%, #2C0A2F 100%)',
    minHeight: '100vh',
    padding: theme.spacing(4),
    position: 'relative',
    '&::before': {
        content: '""',
        position: 'absolute',
        top: 0,
        left: 0,
        right: 0,
        bottom: 0,
        background: 'url("/mystical-pattern.png")',
        opacity: 0.05,
        pointerEvents: 'none'
    }
}));

const CrystalFrame = styled(Box)(({ theme }) => ({
    background: 'linear-gradient(165deg, rgba(199, 169, 74, 0.1) 0%, rgba(199, 169, 74, 0.05) 100%)',
    borderRadius: '15px',
    padding: theme.spacing(3),
    border: '1px solid rgba(199, 169, 74, 0.2)',
    boxShadow: '0 0 20px rgba(199, 169, 74, 0.1)',
    backdropFilter: 'blur(5px)',
    marginBottom: theme.spacing(4)
}));

const MysticalPagination = styled(Pagination)(({ theme }) => ({
    '& .MuiPaginationItem-root': {
        color: '#E5D0CC',
        '&:hover': {
            backgroundColor: 'rgba(199, 169, 74, 0.2)',
        },
        '&.Mui-selected': {
            backgroundColor: 'rgba(199, 169, 74, 0.3)',
            borderColor: '#C7A94A',
        }
    }
}));

const LoadingSpinner = styled(CircularProgress)(({ theme }) => ({
    color: '#C7A94A',
    '&::after': {
        content: '""',
        position: 'absolute',
        top: -5,
        left: -5,
        right: -5,
        bottom: -5,
        border: '2px solid rgba(199, 169, 74, 0.2)',
        borderRadius: '50%',
        animation: 'ripple 1.5s infinite'
    }
}));

function SearchResults() {
    const [services, setServices] = useState([]);
    const [loading, setLoading] = useState(false);
    const [error, setError] = useState(null);
    const [page, setPage] = useState(1);
    const [totalPages, setTotalPages] = useState(0);
    const [searchParams, setSearchParams] = useState({
        q: '',
        category: '',
        min_price: '',
        max_price: '',
        page: 1
    });

    const fetchServices = async (params) => {
        setLoading(true);
        try {
            const queryString = new URLSearchParams(params).toString();
            const response = await fetch(`http://localhost:5000/services/search?${queryString}`);
            const data = await response.json();
            setServices(data.items);
            setTotalPages(data.pages);
        } catch (err) {
            setError('Failed to fetch services');
        } finally {
            setLoading(false);
        }
    };

    useEffect(() => {
        fetchServices(searchParams);
    }, [searchParams]);

    return (
        <MysticalContainer>
            <CrystalFrame>
                <SearchBar 
                    onSearch={(params) => setSearchParams({ ...params, page: 1 })}
                    initialValues={searchParams}
                />
            </CrystalFrame>

            {loading && (
                <Box sx={{ display: 'flex', justifyContent: 'center', py: 6 }}>
                    <LoadingSpinner size={60} />
                </Box>
            )}

            {error && (
                <Alert 
                    severity="error" 
                    sx={{ 
                        my: 2,
                        backgroundColor: 'rgba(130, 25, 25, 0.9)',
                        color: '#E5D0CC',
                        border: '1px solid #962c2c'
                    }}
                >
                    {error}
                </Alert>
            )}

            <Grid container spacing={3}>
                {services.map(service => (
                    <Grid item xs={12} sm={6} md={4} key={service.id}>
                        <ServiceCard service={service} />
                    </Grid>
                ))}
            </Grid>

            {totalPages > 1 && (
                <Box sx={{ display: 'flex', justifyContent: 'center', mt: 6, mb: 4 }}>
                    <MysticalPagination 
                        count={totalPages}
                        page={page}
                        onChange={(e, value) => setSearchParams({...searchParams, page: value})}
                        size="large"
                    />
                </Box>
            )}
        </MysticalContainer>
    );
}

export default SearchResults;