<<<<<<< HEAD
#  Analiza e Sistemit të Bursave - FSHN (2023-2026)
=======
#  Analiza e Bursave - FSHN (2023-2026)
>>>>>>> 720e00a9b6ec081541d33e4a76ef9f2047fe24a5

![Python](https://img.shields.io/badge/Python-3.8+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-1.3+-150458?style=for-the-badge&logo=pandas&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Matplotlib-3.4+-ffffff?style=for-the-badge&logo=python&logoColor=black)
<<<<<<< HEAD
![Status](https://img.shields.io/badge/Status-Completed-success?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)

##  Përmbledhja e Projektit
Ky projekt synon analizimin e shpërndarjes së bursave studentore në Fakultetin e Shkencave të Natyrës për një periudhë 3-vjeçare. Sfida kryesore ishte unifikimi i të dhënave nga **17 burime të ndryshme (PDF dhe Excel)**, të cilat paraqitnin parregullsi strukturore dhe emërtimi.

##  Metodologjia dhe Përpunimi i të Dhënave (ETL Process)
Puna më voluminoze e këtij projekti konsistoi në transformimin e të dhënave bruto në informacion të saktë analitik. Procesi u nda në këto faza:

### 1. Digjitalizimi dhe Standardizimi (Manual & Logjik)
* **Konvertimi:** Të dhënat fillestare ishin në **17 skedarë PDF** të formatuar në mënyra të ndryshme. Ato u konvertuan manualisht në Excel, një nga një.
* **Harmonizimi i Strukturës:** Meqenëse skedarët origjinalë kishin skema të ndryshme (kolona që mungonin ose ishin tepër në varësi të vitit), u bë selektimi i kolonave të nevojshme dhe fshirja e atyre të parëndësishme për të krijuar një standard unik.

### 2. Pasurimi i të Dhënave (Data Enrichment)
Shumë të dhëna (si Dega ose Viti) mungonin në listat origjinale. Për t'i plotësuar ato u ndoqën dy metoda kërkimore:
* **Web Scraping Manual:** Kërkimi i emrave në listat publike të faqes zyrtare të FSHN për të verifikuar degën e saktë.
* **Deduktimi Kontekstual:** Përdorimi i logjikës pozicionale (duke parë studentin paraardhës dhe pasardhës në listë) për të plotësuar fushat bosh aty ku struktura e lejonte.
* **Shtimi i Kolonës "Ligji":** U krijua një kolonë e re për të identifikuar bazën ligjore (VKM), gjë që mundësoi kategorizimin e saktë të arsyeve të përfitimit (psh. ndarjen e saktë mes "Ekselencës" dhe "Ndihmës Ekonomike").

### 3. Automatizimi me Python
Pas bashkimit të 17 skedarëve në një dataset të vetëm ("Master Dataset"), u përdor Python për pastrimin final:
* Heqja e hapësirave të panevojshme (`strip`).
* Standardizimi i emrave të studentëve dhe degëve (formatimi `Title Case`).

##  Gjetjet Kryesore (Insights)

### 1. Dominimi i Degëve STEM
Degët e teknologjisë udhëheqin listat e përfituesve, ku **Informatika** mban numrin më të lartë të studentëve në të tre vitet (piku në 2024-2025 me 735 studentë).

### 2. Kriteret e Përfitimit
Kategoria **"Mesatare 6-9"** mbetet shtylla kryesore e sistemit të bursave, e ndjekur nga kriteret sociale si **"Ndihma Ekonomike"** dhe statuset e veçanta.

### 3. Sfida e Ekselencës (Zbulimi Kritik)
Gjurmimi i studentëve që hyjnë në universitet si ekselentë (Viti 1 me mesatare 9-10) zbuloi një rënie drastike:
* **Brezit 2024-2025:** Nga **478 studentë** ekselentë në vitin e parë, vetëm **9 prej tyre (1.9%)** arritën ta ruanin këtë status në vitin e dytë.
* Ky rezultat evidenton hendekun e vështirësisë akademike dhe nevojën për mbështetje të shtuar për studentët e vitit të parë.

##  Struktura e Skedarëve
* `analiza.ipynb`: Notebook-u me kodin e plotë dhe grafikët.
* `C:\Users\USER\Downloads\excelat\Studentet_Full_Cleaned_Final2.xlsx`: Folderi që përmban datasetin e pastruar (për arsye privatësie, të dhënat sensitive janë anonimizuara).


---
**Punoi: Adisa** *Master në Inxhinieri Matematike dhe Informatike, FSHN.*
=======
![Status](https://img.shields.io/badge/Status-In%20Progress-orange?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)

##  Përmbledhja e Projektit
Ky projekt realizon një analizë të detajuar të të dhënave mbi përfituesit e bursave në Fakultetin e Shkencave të Natyrës (FSHN). Projekti përpunon të dhëna të grumbulluara nga 17 burime të ndryshme (PDF/Excel) për të nxjerrë trende demografike dhe akademike.
>>>>>>> 720e00a9b6ec081541d33e4a76ef9f2047fe24a5
