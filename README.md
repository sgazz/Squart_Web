# 🎮 Squart

Squart je strategijska logička igra za dva igrača inspirisana igrom Domineering, ali sa izmenjenim pravilima.

## 📖 O igri

U igri Squart, dva igrača naizmenično postavljaju žetone na tablu. **Plavi igrač** postavlja horizontalne žetone (dva polja širine), a **crveni igrač** postavlja vertikalne žetone (dva polja visine). Cilj igre je prisiliti protivnika da ostane bez validnih poteza. Pobednik je igrač koji je odigrao poslednji validni potez.

## ✨ Funkcionalnosti

### 🎯 Gameplay
- ✅ **Tabla različitih veličina** (od 5×5 do 20×20, podrazumevano 7×7)
- ✅ **Crna polja** koja se ne mogu koristiti (17-19% od ukupnih polja)
- ✅ **Player vs Player** - igraj sa prijateljem
- ✅ **Player vs AI** - igraj protiv računara sa 4 nivoa težine:
  - Easy - Slučajni potezi
  - Medium - Osnovne strategije
  - Hard - Napredniji AI
  - Expert - Minimax algoritam sa alpha-beta pruning
- ✅ **Šahovski tajmer** (1-10 minuta po igraču ili neograničeno)

### 🎨 UI/UX
- ✅ **Animacije** za postavljanje žetona
- ✅ **Zvučni efekti** - token place, win, lose, tick, invalid
- ✅ **Haptički feedback** (vibracija na mobilnim uređajima)

### 💾 Persistence
- ✅ **Auto-save** tekuće partije
- ✅ **Settings** 

## 🎮 Kako igrati

### 🎯 Osnovna Pravila

- **Plavi igrač** postavlja žeton **horizontalno** (polje na koje klikne i polje desno od njega)
- **Crveni igrač** postavlja žeton **vertikalno** (polje na koje klikne i polje ispod njega)
- **Crna polja** se ne mogu koristiti - nasumično raspodeljena na tabli (17-19%)
- Igra se završava kada igrač na potezu nema validni potez ili kada mu istekne vreme
- **Pobednik** je igrač koji je odigrao poslednji validni potez

### 👤 Ko Igra Prvi?

#### **Player vs Player Mode:**

Pre pokretanja nove igre, možeš izabrati ko će igrati prvi:
- **Plavi igra prvi** (podrazumevano) - plavi odigrava prvi potez
- **Crveni igra prvi** - crveni odigrava prvi potez

**Napomena**: U PvP modu, **plavi UVEK igra horizontalne žetone** i **crveni UVEK igra vertikalne žetone**, bez obzira ko igra prvi. Ovo znači:
- Ako plavi igra prvi → plavi postavlja horizontalni žeton
- Ako crveni igra prvi → crveni postavlja vertikalni žeton

#### **Player vs AI Mode:**

U AI modu imaš **potpunu kontrolu** nad postavkama:

1. **Ko si ti (boja)**:
   - Možeš izabrati da budeš **plavi** ili **crveni**
   - Ako si plavi → igraš horizontalne žetone
   - Ako si crveni → igraš vertikalne žetone

2. **Ko igra prvi**:
   - **Ti (human)** - ti počinješ partiju
   - **AI** - računar odigrava prvi potez

3. **Kombinacije** (4 moguće):
   - Ti si plavi + igraš prvi → plavi (ti) otvara igru horizontalnim žetonom
   - Ti si plavi + AI igra prvi → crveni (AI) otvara igru vertikalnim žetonom
   - Ti si crveni + igraš prvi → crveni (ti) otvara igru vertikalnim žetonom
   - Ti si crveni + AI igra prvi → plavi (AI) otvara igru horizontalnim žetonom

**Važno**: Boja određuje **orijentaciju žetona**, a izbor "ko igra prvi" određuje **redosled poteza**.
