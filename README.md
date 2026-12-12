# Persiapan Ramadan · Putik.Era

Website: https://putikera.github.io/Ramadhan/

- `index.html` disalin dari artifact claude.ai dengan `tools/migrate.py` (gambar dan font dipisah ke `img/` dan `fonts/`, GoatCounter dipasang).
- `hp.css` berisi penyesuaian ukuran huruf khusus layar HP. File ini terpisah supaya tetap terpakai setiap kali `index.html` disalin ulang dari artifact.

Cara salin ulang dari artifact: `python3 tools/migrate.py <index.html dari artifact> .`
