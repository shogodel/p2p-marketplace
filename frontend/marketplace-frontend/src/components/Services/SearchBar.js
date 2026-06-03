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
    Typography
} from '@mui/material';
import SearchIcon from '@mui/icons-material/Search';

function SearchBar({ onSearch }) {
    const [searchParams, setSearchParams] = useState({
        q: '',
        category: '',
        min_price: '',
        max_price: '',
        sort: 'created_at'
    });

    const handleSearch = () => {
        onSearch(searchParams);
    };

    return (
        <Box sx={{ p: 2, backgroundColor: 'background.paper', borderRadius: 1 }}>
            <Box sx={{ display: 'flex', gap: 2, mb: 2 }}>
                <TextField
                    fullWidth
                    label="Search Services"
                    value={searchParams.q}
                    onChange={(e) => setSearchParams({...searchParams, q: e.target.value})}
                />
                <Button 
                    variant="contained" 
                    onClick={handleSearch}
                    startIcon={<SearchIcon />}
                >
                    Search
                </Button>
            </Box>
            
            <Box sx={{ display: 'flex', gap: 2 }}>
                <FormControl fullWidth>
                    <InputLabel>Sort By</InputLabel>
                    <Select
                        value={searchParams.sort}
                        onChange={(e) => setSearchParams({...searchParams, sort: e.target.value})}
                    >
                        <MenuItem value="created_at">Latest</MenuItem>
                        <MenuItem value="price_asc">Price: Low to High</MenuItem>
                        <MenuItem value="price_desc">Price: High to Low</MenuItem>
                    </Select>
                </FormControl>

                <FormControl fullWidth>
                    <Typography>Price Range</Typography>
                    <Slider
                        value={[searchParams.min_price || 0, searchParams.max_price || 1000]}
                        onChange={(e, newValue) => setSearchParams({
                            ...searchParams,
                            min_price: newValue[0],
                            max_price: newValue[1]
                        })}
                        valueLabelDisplay="auto"
                        min={0}
                        max={1000}
                    />
                </FormControl>
            </Box>
        </Box>
    );
}

export default SearchBar;