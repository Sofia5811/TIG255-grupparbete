# Skyddsrum i Västra Götalands län – databas

Hämtad 2026-12-09 från MCF:s öppna data (dataversion 2026-12-08).
**10 476 skyddsrum med totalt 1 118 472 platser** i 43 av länets 49 kommuner
(Bollebygd, Färgelanda, Grästorp, Orust, Tanum och Tranemo har inga skyddsrum i registret).

## Filer
| Fil | Användning |
|---|---|
| `skyddsrum_vgr.csv` | Öppna i Excel/Google Sheets |
| `skyddsrum_vgr.geojson` | Kartor: QGIS, geojson.io, Leaflet/Mapbox i en app |
| `skyddsrum_vgr.sqlite` | Databas: tabell `skyddsrum` + vy `per_kommun` (öppna i t.ex. DB Browser for SQLite) |
| `bygg_skyddsrum_vgr.py` | Skriptet som bygger om allt med färsk data |

## Fält
- `skyddsrum_nr` – MCF:s skyddsrumsnummer (unikt)
- `fastighet_adress` – oftast **fastighetsbeteckning** (t.ex. "Brandsbo 1:181"), inte gatuadress
- `kommun`, `kommunkod`
- `antal_platser`
- `status` – "Skyddsrum" eller "Tillfällig begränsning"
- `typ` – Normal / Special
- `lat`, `lon` – WGS84 (samma som Google Maps)
- `mcf_inspire_id`, `datum_version`

## Källa och licens
- Skyddsrum: Myndigheten för civilt försvar (MCF, tidigare MSB). Metadata i Geodataportalen anger
  "inga begränsningar" för användning och åtkomst. Ange MCF som källa.
  - OGC API: https://inspire.mcf.se/skyddsrum/ogc/features/v1/
  - Nedladdning (hela Sverige): https://inspire.mcf.se/nedladdning/filer/geopackage/Skyddsrum_EPSG3006.gpkg
    och https://inspire.mcf.se/nedladdning/filer/shape/Skyddsrum.zip
  - Infosida: https://www.mcf.se/sv/verktyg--tjanster/skyddsrum---nedladdningstjanst/
- Kommungränser (förenklade, för att sätta kommun): https://github.com/okfse/sweden-geojson
  Skyddsrum som ligger strax utanför den förenklade kustlinjen (≤ 3 km) knyts till närmaste kommun.

## Uppdatera själv
MCF uppdaterar registret löpande. Kör i Terminal (Mac har Python 3):

```
cd mappen-där-skriptet-ligger
python3 bygg_skyddsrum_vgr.py
```
Det tar ca 15 sekunder och skriver över de tre filerna.

**Utan programmering (QGIS):** Lager → Lägg till lager → WFS/OGC API-Features, ange
`https://inspire.mcf.se/skyddsrum/ogc/features/v1/`, lägg till lagret, klipp mot Västra Götaland och
exportera som CSV/GeoJSON/GeoPackage.

**Direkt i en app:** API:t går att anropa direkt, t.ex.
`https://inspire.mcf.se/skyddsrum/ogc/features/v1/collections/US_civilProtectionSite/items?f=json&bbox=11.9,57.6,12.1,57.8&limit=100`
ger skyddsrummen inom en ruta (lon/lat), vilket räcker för "närmaste skyddsrum"-funktionen.

## Exempel-SQL
```sql
SELECT * FROM per_kommun;                                    -- antal och platser per kommun
SELECT * FROM skyddsrum WHERE kommun = 'Göteborg' ORDER BY antal_platser DESC LIMIT 10;
-- närmaste skyddsrum till en punkt (ungefärligt)
SELECT *, (lat-57.7089)*(lat-57.7089) + ((lon-11.9746)*0.53)*((lon-11.9746)*0.53) AS d
FROM skyddsrum ORDER BY d LIMIT 5;
```
