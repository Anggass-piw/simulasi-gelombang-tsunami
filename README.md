# simulasi-gelombang-tsunami

Simulasi numerik 2D shallow water equations untuk propagasi gelombang tsunami di atas batimetri sintetis, dengan sponge layer dan animasi GIF.

## Struktur Proyek

```
simulasi-gelombang-tsunami/
├── .gitignore
├── README.md
├── requirements.txt
├── configs/
│   ├── scenario_params.yaml
├── outputs/
├── src/
│   ├── animate_wave.py
│   ├── bathymetry.py
│   ├── boundary_conditions.py
│   ├── shallow_water_2d.py
```

## Cara Menjalankan

```bash
pip install -r requirements.txt
python src/shallow_water_2d.py
python src/animate_wave.py
```

Parameter skenario diatur di `configs/scenario_params.yaml`; animasi tersimpan di `outputs/tsunami_wave.gif`.

## Catatan Data

Data di folder `data/` adalah data sintetis/contoh yang dihasilkan dengan seed tetap
agar proyek dapat dijalankan langsung. Ganti dengan data asli (BMKG, BPS, OpenStreetMap,
dsb.) dengan skema kolom yang sama.

## Lisensi

MIT
