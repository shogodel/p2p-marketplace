import React, { useState } from 'react';
import { 
    Box, 
    TextField, 
    Button, 
    FormControl,
    InputLabel,
    Select,
    MenuItem,
    Slider,
    Typography,
    Grid
} from '@mui/material';
import SearchIcon from '@mui/icons-material/Search';

function ServiceSearch({ onSearch }) {
    const [searchParams, setSearchParams] = useState({
        q: '',
        category: '',
        min_price: 0,
        max_price: 1000,
        page: 1
    });

    const handleSearch = async () => {
        try {
            const params = new URLSearchParams({
                ...searchParams,
                min_price: searchParams.min_price.toString(),
                max_price: searchParams.max_price.toString()
            });
            
            const response = await fetch(`http://localhost:5000/services/search?${params}`);
            if (!response.ok) throw new Error('Search failed');
            
            const data = await response.json();
            onSearch(data);
        } catch (error) {
            console.error('Search error:', error);
        }
    };

    return (
        <Box sx={{ 
            p: 3, 
            bgcolor: 'background.paper', 
            borderRadius: 2,
            boxShadow: 1
        }}>
            <Grid container spacing={2}>
                <Grid item xs={12}>
                    <TextField
                        fullWidth
                        label="Search mystical services"
                        value={searchParams.q}
                        onChange={(e) => setSearchParams({...searchParams, q: e.target.value})}
                        InputProps={{
                            endAdornment: (
                                <Button
                                    variant="contained"
                                    onClick={handleSearch}
                                    startIcon={<SearchIcon />}
                                >
                                    Search
                                </Button>
                            )
                        }}
                    />
                </Grid>
                
                <Grid item xs={12} md={6}>
                    <FormControl fullWidth>
                        <InputLabel>Category</InputLabel>
                        <Select
                            value={searchParams.category}
                            onChange={(e) => setSearchParams({...searchParams, category: e.target.value})}
                        >
                            <MenuItem value="">All Categories</MenuItem>
                            <MenuItem value="tarot">Tarot Reading</MenuItem>
                            <MenuItem value="astrology">Astrology</MenuItem>
                            <MenuItem value="numerology">Numerology</MenuItem>
                        </Select>
                    </FormControl>
                </Grid>

                <Grid item xs={12} md={6}>
                    <Typography gutterBottom>Price Range</Typography>
                    <Slider
                        value={[searchParams.min_price, searchParams.max_price]}
                        onChange={(e, newValue) => setSearchParams({
                            ...searchParams,
                            min_price: newValue[0],
                            max_price: newValue[1]
                        })}
                        valueLabelDisplay="auto"
                        min={0}
                        max={1000}
                    />
                </Grid>
            </Grid>
        </Box>
    );
}

export default ServiceSearch;