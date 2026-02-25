import pandas as pd
import numpy as np
import os
import pdfplumber
import re

# ==============================================================================
# 1. KONFIGURIMI
# ==============================================================================
input_file = r'C:\Users\USER\Downloads\excelat\MASTER_ANALIZA_FINAL.xlsx'
output_folder = r'C:\Users\USER\Downloads\excelat'

# Folderi ku ke futur 8 PDF-të e fakultetit
# KUJDES: Sigurohu që ky folder ekziston
pdf_folder = r'C:\Users\USER\OneDrive\Desktop\Referenca_studentore' 

# Krijojmë folderin output nëse nuk ekziston (që të mos japë error)
if not os.path.exists(output_folder):
    try:
        os.makedirs(output_folder)
    except:
        pass

# ==============================================================================
# 2. PROCESI I BASHKIMIT (KODI YT I VJETËR)
# ==============================================================================
print("Duke lexuar të gjitha Sheets nga Exceli...")

try:
    all_sheets = pd.read_excel(input_file, sheet_name=None)
    dfs = []

    for sheet_name, df in all_sheets.items():
        # Pastrojmë emrat e kolonave
        df.columns = df.columns.astype(str).str.strip().str.upper()
        df = df.dropna(how='all')
        df['BURIMI'] = sheet_name
        dfs.append(df)
        print(f"✅ U lexua Excel: {sheet_name}")

    master_df = pd.concat(dfs, ignore_index=True)
    print(f"\nU bashkuan {len(master_df)} rreshta total.")

except Exception as e:
    # Nëse file është vetëm një sheet, e lexojmë direkt
    print("File nuk ka sheets ose dha error, po e lexoj direkt...")
    master_df = pd.read_excel(input_file)

# ==============================================================================
# 3. STANDARDIZIMI I KOLONAVE (KODI YT I VJETËR)
# ==============================================================================
print("Duke pastruar kolonat...")

# 1. Rregullimi i EMRIT
if 'EMER MBIEMER' in master_df.columns:
    master_df = master_df.rename(columns={'EMER MBIEMER': 'EMRI'})

# 2. Rregullimi i DEGËS
if 'PROGRAM STUDIMI' in master_df.columns:
    if 'DEGA' not in master_df.columns:
        master_df['DEGA'] = master_df['PROGRAM STUDIMI']
    else:
        master_df['DEGA'] = master_df['DEGA'].fillna(master_df['PROGRAM STUDIMI'])
    master_df = master_df.drop(columns=['PROGRAM STUDIMI'])

# 3. Rregullimi i LEKËVE
master_df['VLERA_FINANCIARE'] = np.nan
cols_money = ['EFEKTI FINANCIAR', 'EFEKTI', 'VLERA', 'EFEKTI FINANACIAR']

for col in cols_money:
    if col in master_df.columns:
        master_df['VLERA_FINANCIARE'] = master_df['VLERA_FINANCIARE'].fillna(master_df[col])
        master_df = master_df.drop(columns=[col])

# 4. Rregullimi i KATEGORISË
master_df['KATEGORIA'] = np.nan
cols_kat = ['KRITERI', 'KATEGORIA PERJASHTIMORE', 'KATEGORIA PËRJASHTIMORE']

for col in cols_kat:
    if col in master_df.columns:
        master_df['KATEGORIA'] = master_df['KATEGORIA'].fillna(master_df[col])
        master_df = master_df.drop(columns=[col])

# ==============================================================================
# 4. VETË-SHËRIMI I BRENDSHËM (KODI YT I VJETËR)
# ==============================================================================
print("Duke aplikuar Vetë-Shërimin (Excel fixing Excel)...")

if 'EMRI' in master_df.columns and 'DEGA' in master_df.columns:
    master_df['Key'] = master_df['EMRI'].astype(str).str.strip().str.upper()

    good_data = master_df[
        (master_df['DEGA'].astype(str).str.len() > 10) & 
        (~master_df['DEGA'].astype(str).str.upper().isin(['BACHELOR', 'NAN', 'NONE']))
    ].copy()
    
    good_data = good_data.drop_duplicates(subset=['Key'])
    reference_map_internal = good_data.set_index('Key')['DEGA'].to_dict()

    def fix_dega_internal(row):
        curr = str(row['DEGA']).strip()
        if curr.upper() in ['NAN', 'NONE', 'BACHELOR', '', 'NAN'] or len(curr) < 5:
            return reference_map_internal.get(row['Key'], row['DEGA'])
        return row['DEGA']

    master_df['DEGA'] = master_df.apply(fix_dega_internal, axis=1)

# ==============================================================================
# 5. PASURIMI NGA PDF-TË (PJESA E PERMIRESUAR)
# ==============================================================================
print("\n--- FAZA E RE: LEXIMI I PDF-ve ---")

def pastro_emrin_deges_pdf(filename):
    name = filename.replace('.pdf', '').replace('.PDF', '')
    name = re.sub(r'_Viti_\d+_', '', name)
    name = name.replace('_', ' ').title()
    name = name.replace('Bachelor Ne ', '')
    return name.strip()

reference_dict_pdf = {}

if not os.path.exists(pdf_folder):
    print(f"⚠️ KUJDES: Folderi '{pdf_folder}' nuk u gjet! Kontrollo path-in.")
else:
    pdf_files = [f for f in os.listdir(pdf_folder) if f.lower().endswith('.pdf')]
    print(f"U gjetën {len(pdf_files)} PDF. Duke i analizuar...")

    for pdf_file in pdf_files:
        dega_sakte = pastro_emrin_deges_pdf(pdf_file)
        file_path = os.path.join(pdf_folder, pdf_file)
        
        try:
            with pdfplumber.open(file_path) as pdf:
                for page in pdf.pages:
                    table = page.extract_table()
                    if table:
                        for row in table:
                            # Pastrojmë qelizat
                            row_clean = [str(cell).strip() if cell else "" for cell in row]
                            
                            # Filtrojmë numrat dhe titujt
                            parts = []
                            for cell in row_clean:
                                # Marrim pjesët e emrit (jo numrat)
                                if not cell.replace('.', '').isdigit() and len(cell) > 1:
                                    # Injorojmë fjalët e kokës së tabelës
                                    if cell.upper() not in ["NR", "EMËR", "EMER", "ATESI", "MBIEMËR", "MBIEMER"]:
                                        parts.append(cell)
                            
                            if len(parts) >= 2:
                                # Varianti 1: EMËR PLOTË (Psh: Anisa Astrit Hoxha)
                                full_name = " ".join(parts).upper().strip()
                                reference_dict_pdf[full_name] = dega_sakte
                                
                                # Varianti 2: EMËR THJESHT (Psh: Anisa Hoxha)
                                # Kjo ndihmon kur Excel nuk e ka emrin e babait
                                simple_name = f"{parts[0]} {parts[-1]}".upper().strip()
                                if simple_name not in reference_dict_pdf:
                                    reference_dict_pdf[simple_name] = dega_sakte
            
            print(f"📖 U lexua PDF: {dega_sakte}")
        except Exception as e:
            print(f"❌ Error te PDF {pdf_file}: {e}")

    print(f"U mblodhën {len(reference_dict_pdf)} kombinime emrash nga PDF-të.")

    # Aplikojmë rregullimin nga PDF-të tek Excel-i Master
    print("Duke plotësuar boshllëqet e mbetura me të dhënat e PDF-ve...")
    
    def fix_dega_external(row):
        current_dega = str(row['DEGA']).strip()
        
        # Marrim emrin nga Exceli
        emri_excel_raw = str(row['EMRI']).strip().upper()
        emri_excel = " ".join(emri_excel_raw.split()) # Heqim hapësirat extra
        
        # A duhet ta rregullojmë?
        is_bad = "BACHELOR" in current_dega.upper() or \
                 len(current_dega) < 5 or \
                 current_dega.lower() == 'nan'
        
        if is_bad:
            # PROVA 1: Kërkim Fiks (Emri i plotë == Emri i plotë)
            if emri_excel in reference_dict_pdf:
                return reference_dict_pdf[emri_excel]
            
            # PROVA 2: Kërkim i Thjeshtuar (Emër Mbiemër)
            # Nëse Exceli ka "Anisa Astrit Hoxha", provojmë "Anisa Hoxha"
            parts = emri_excel.split()
            if len(parts) >= 3:
                simple_key = f"{parts[0]} {parts[-1]}"
                if simple_key in reference_dict_pdf:
                    return reference_dict_pdf[simple_key]
            
            # PROVA 3: E anasjellta
            # Nëse Exceli ka "Anisa Hoxha", por PDF ka "Anisa Astrit Hoxha"
            # Kjo është më e vështirë, por mund të bëhet një kontroll tjetër
            # Për momentin po mbajmë dy të parat që janë më të sigurtat.
        
        return row['DEGA']

    # Zëvendësojmë
    master_df['DEGA_FIXED'] = master_df.apply(fix_dega_external, axis=1)
    
    # Numërojmë ndryshimet
    ndryshimet = master_df[master_df['DEGA'] != master_df['DEGA_FIXED']].shape[0]
    print(f"🔥 U përmirësuan {ndryshimet} rreshta nga PDF-të!")
    
    master_df['DEGA'] = master_df['DEGA_FIXED']
    master_df = master_df.drop(columns=['DEGA_FIXED'])

# ==============================================================================
# 6. RUAJTJA FINALE
# ==============================================================================
# Filtrojmë kolonat finale
priority = ['BURIMI', 'EMRI', 'DEGA', 'VITI', 'VLERA_FINANCIARE', 'KATEGORIA']
final_cols = [c for c in priority if c in master_df.columns]
others = [c for c in master_df.columns if c not in final_cols and c != 'Key']

master_df = master_df[final_cols + others]

output_path = os.path.join(output_folder, 'MASTER_ANALIZA_FINAL1.xlsx')
master_df.to_excel(output_path, index=False)

print("\n" + "="*50)
print(f"SUKSES TOTAL! File u ruajt në: {output_path}")
print("="*50)