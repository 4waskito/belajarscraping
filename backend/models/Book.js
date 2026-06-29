const mongoose = require('mongoose');

// Menentukan struktur data buku di MongoDB
const BookSchema = new mongoose.Schema({
    judul: { type: String, required: true },
    harga: { type: String, required: true },
    rating: { type: Number, required: true },
    stok: { type: String, required: true },
    scrapedAt: { type: Date, default: Date.now } // Mencatat waktu kapan data diambil
});

// Ekspor model ini agar bisa dipakai di file server.js
module.exports = mongoose.model('Book', BookSchema);