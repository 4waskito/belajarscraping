const express = require('express');
const mongoose = require('mongoose');
const cors = require('cors');
const fs = require('fs');       
const path = require('path');   
require('dotenv').config();

// Skema Data Berita TechCrunch
const NewsSchema = new mongoose.Schema({
    judul: String,
    link: String,
    deskripsi: String,
    waktu: String
});
const News = mongoose.model('News', NewsSchema);

const app = express();
const PORT = process.env.PORT || 5000;

app.use(cors());
app.use(express.json());

mongoose.connect(process.env.MONGO_URI)
    .then(() => console.log('🍃 MongoDB Terhubung untuk Data Berita Real-Time!'))
    .catch((err) => console.error(err));

// API Sinkronisasi Berita TechCrunch
app.get('/api/sync', async (req, res) => {
    try {
        const jsonPath = path.join(__dirname, '../scraper/data_berita.json'); 
        const rawData = fs.readFileSync(jsonPath, 'utf-8');
        const dataBerita = JSON.parse(rawData);

        await News.deleteMany({});
        await News.insertMany(dataBerita);

        res.json({ success: true, message: '🔄 Berita TechCrunch Berhasil Masuk Database!', total_data: dataBerita.length });
    } catch (error) {
        res.status(500).json({ success: false, message: error.message });
    }
});

// API Ambil Berita
app.get('/api/news', async (req, res) => {
    try {
        const news = await News.find(); 
        res.json(news);
    } catch (error) {
        res.status(500).json({ success: false, message: error.message });
    }
});

app.listen(PORT, () => console.log(`🚀 Server Berita jalan di port ${PORT}`));