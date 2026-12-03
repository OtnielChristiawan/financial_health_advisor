import docx
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

def set_cell_background(cell, fill_hex):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>')
    tcPr.append(shd)

def set_cell_margins(cell, top=100, bottom=100, left=150, right=150):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = parse_xml(f'<w:tcMar {nsdecls("w")}><w:top w:w="{top}" w:type="dxa"/><w:bottom w:w="{bottom}" w:type="dxa"/><w:left w:w="{left}" w:type="dxa"/><w:right w:w="{right}" w:type="dxa"/></w:tcMar>')
    tcPr.append(tcMar)

def create_questionnaire_docx():
    doc = Document()

    # Page setup
    sections = doc.sections
    for section in sections:
        section.top_margin = Inches(0.8)
        section.bottom_margin = Inches(0.8)
        section.left_margin = Inches(0.85)
        section.right_margin = Inches(0.85)

    # Style colors
    PRIMARY = RGBColor(27, 67, 50)      # Dark emerald green
    SECONDARY = RGBColor(52, 78, 65)    # Muted green
    TEXT_COLOR = RGBColor(33, 37, 41)   # Off-black
    MUTED_GRAY = RGBColor(108, 117, 125)

    # Base font
    normal_style = doc.styles['Normal']
    normal_style.font.name = 'Calibri'
    normal_style.font.size = Pt(10.5)
    normal_style.font.color.rgb = TEXT_COLOR

    # Header / Title
    title_p = doc.add_paragraph()
    title_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    title_p.paragraph_format.space_before = Pt(0)
    title_p.paragraph_format.space_after = Pt(2)
    run_inst = title_p.add_run("INSTRUMEN VALIDASI AHLI AKUNTANSI")
    run_inst.bold = True
    run_inst.font.size = Pt(15)
    run_inst.font.color.rgb = PRIMARY

    sub_p = doc.add_paragraph()
    sub_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    sub_p.paragraph_format.space_before = Pt(0)
    sub_p.paragraph_format.space_after = Pt(2)
    run_sub = sub_p.add_run("EVALUASI LOGIKA INFERENSI DIAGNOSTIK KESEHATAN FINANSIAL UMKM")
    run_sub.bold = True
    run_sub.font.size = Pt(12)
    run_sub.font.color.rgb = SECONDARY

    proj_p = doc.add_paragraph()
    proj_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    proj_p.paragraph_format.space_before = Pt(0)
    proj_p.paragraph_format.space_after = Pt(14)
    run_proj = proj_p.add_run("Sistem Pakar RuangUsaha Berbasis SAK EMKM & Knowledge-Based Reasoning (OWL 2 DL / SWRL)\nProgram Studi Sains Data — Fakultas Teknologi Informasi dan Sains Data\nUniversitas Sebelas Maret Surakarta (2026)")
    run_proj.font.size = Pt(9.5)
    run_proj.font.color.rgb = MUTED_GRAY

    # Horizontal divider
    p_div = doc.add_paragraph()
    p_div.paragraph_format.space_before = Pt(0)
    p_div.paragraph_format.space_after = Pt(10)
    r_div = p_div.add_run("―" * 58)
    r_div.font.color.rgb = RGBColor(200, 215, 205)

    # Section A: Profil Ahli / Validator
    h_a = doc.add_paragraph()
    h_a.paragraph_format.space_before = Pt(6)
    h_a.paragraph_format.space_after = Pt(4)
    r_ha = h_a.add_run("A. IDENTITAS AHLI / VALIDATOR")
    r_ha.bold = True
    r_ha.font.size = Pt(11)
    r_ha.font.color.rgb = PRIMARY

    t_prof = doc.add_table(rows=4, cols=2)
    t_prof.alignment = WD_TABLE_ALIGNMENT.CENTER
    t_prof.autofit = False

    prof_data = [
        ("Nama Lengkap & Gelar", ": ............................................................................................................"),
        ("Profesi / Jabatan", ": ............................................................................................................"),
        ("Institusi / Kantor Jasa", ": ............................................................................................................"),
        ("Pengalaman Akuntansi", ": ................ Tahun    (Keahlian: [  ] Akuntansi Keuangan  [  ] Audit  [  ] UMKM)")
    ]

    for idx, (lbl, val) in enumerate(prof_data):
        row = t_prof.rows[idx]
        cell_0 = row.cells[0]
        cell_1 = row.cells[1]
        cell_0.width = Inches(2.0)
        cell_1.width = Inches(4.8)
        
        p0 = cell_0.paragraphs[0]
        p0.paragraph_format.space_before = Pt(2)
        p0.paragraph_format.space_after = Pt(2)
        r0 = p0.add_run(lbl)
        r0.bold = True
        r0.font.size = Pt(9.5)
        
        p1 = cell_1.paragraphs[0]
        p1.paragraph_format.space_before = Pt(2)
        p1.paragraph_format.space_after = Pt(2)
        r1 = p1.add_run(val)
        r1.font.size = Pt(9.5)

    # Section B: Petunjuk Pengisian
    h_b = doc.add_paragraph()
    h_b.paragraph_format.space_before = Pt(12)
    h_b.paragraph_format.space_after = Pt(4)
    r_hb = h_b.add_run("B. PENGANTAR & PETUNJUK PENGISIAN")
    r_hb.bold = True
    r_hb.font.size = Pt(11)
    r_hb.font.color.rgb = PRIMARY

    p_intro = doc.add_paragraph()
    p_intro.paragraph_format.space_before = Pt(0)
    p_intro.paragraph_format.space_after = Pt(6)
    p_intro.paragraph_format.line_spacing = 1.15
    p_intro.add_run(
        "Kuesioner ini dirancang untuk menguji validitas logika penalaran diagnosis (inference rules) "
        "yang diterapkan pada sistem pakar RuangUsaha. Sistem ini memadukan Standar Akuntansi Keuangan Entitas "
        "Mikro, Kecil, dan Menengah (SAK EMKM - IAI 2016) dengan mesin inferensi ontologi (Pellet Reasoner).\n\n"
        "Bapak/Ibu dimohon memberikan penilaian terhadap kewajaran dan ketepatan aturan diagnosis dengan memberikan "
        "tanda centang (✓) pada skala nilai 1 sampai 5:"
    )

    p_scale = doc.add_paragraph()
    p_scale.paragraph_format.space_before = Pt(2)
    p_scale.paragraph_format.space_after = Pt(12)
    p_scale.paragraph_format.left_indent = Inches(0.2)
    r_sc = p_scale.add_run(
        "• 1 = Sangat Tidak Tepat (STT)\n"
        "• 2 = Tidak Tepat (TT)\n"
        "• 3 = Cukup Tepat (CT)\n"
        "• 4 = Tepat (T)\n"
        "• 5 = Sangat Tepat (ST)"
    )
    r_sc.font.size = Pt(9.5)
    r_sc.font.color.rgb = SECONDARY

    # Section C: Butir Pertanyaan Evaluasi Logika Inferensi
    h_c = doc.add_paragraph()
    h_c.paragraph_format.space_before = Pt(10)
    h_c.paragraph_format.space_after = Pt(4)
    r_hc = h_c.add_run("C. BUTIR EVALUASI LOGIKA INFERENSI DIAGNOSIS KEUANGAN")
    r_hc.bold = True
    r_hc.font.size = Pt(11)
    r_hc.font.color.rgb = PRIMARY

    # Table helper
    def build_eval_table(items, group_title):
        # Group Subheader
        gp = doc.add_paragraph()
        gp.paragraph_format.space_before = Pt(10)
        gp.paragraph_format.space_after = Pt(4)
        rg = gp.add_run(group_title)
        rg.bold = True
        rg.font.size = Pt(10.5)
        rg.font.color.rgb = SECONDARY

        table = doc.add_table(rows=1 + len(items), cols=8)
        table.alignment = WD_TABLE_ALIGNMENT.CENTER
        table.autofit = False

        headers = ["No", "Aturan Inferensi & Premis Logika Finansial", "1", "2", "3", "4", "5", "Catatan / Masukan"]
        col_widths = [Inches(0.4), Inches(3.6), Inches(0.35), Inches(0.35), Inches(0.35), Inches(0.35), Inches(0.35), Inches(1.35)]

        # Header row formatting
        hdr_cells = table.rows[0].cells
        for i, h in enumerate(headers):
            hdr_cells[i].width = col_widths[i]
            p = hdr_cells[i].paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.space_before = Pt(4)
            p.paragraph_format.space_after = Pt(4)
            r = p.add_run(h)
            r.bold = True
            r.font.size = Pt(9)
            r.font.color.rgb = RGBColor(255, 255, 255)
            set_cell_background(hdr_cells[i], "1B4332") # Dark emerald
            set_cell_margins(hdr_cells[i], top=80, bottom=80, left=60, right=60)

        # Content rows
        for row_idx, item in enumerate(items, start=1):
            row_cells = table.rows[row_idx].cells
            for c_idx in range(8):
                row_cells[c_idx].width = col_widths[c_idx]
                set_cell_margins(row_cells[c_idx], top=80, bottom=80, left=80, right=80)
                row_cells[c_idx].vertical_alignment = WD_ALIGN_VERTICAL.CENTER

            # No
            p_no = row_cells[0].paragraphs[0]
            p_no.alignment = WD_ALIGN_PARAGRAPH.CENTER
            r_no = p_no.add_run(str(item["no"]))
            r_no.bold = True
            r_no.font.size = Pt(9.5)

            # Description (Rich text)
            p_desc = row_cells[1].paragraphs[0]
            p_desc.paragraph_format.space_before = Pt(2)
            p_desc.paragraph_format.space_after = Pt(2)
            p_desc.paragraph_format.line_spacing = 1.15
            
            r_title = p_desc.add_run(f"{item['title']} ({item['code']})\n")
            r_title.bold = True
            r_title.font.size = Pt(9.5)
            r_title.font.color.rgb = PRIMARY

            r_premis_lbl = p_desc.add_run("Premis: ")
            r_premis_lbl.bold = True
            r_premis_lbl.font.size = Pt(9)
            p_desc.add_run(f"{item['premis']}\n").font.size = Pt(9)

            r_inf_lbl = p_desc.add_run("Inferensi Sistem: ")
            r_inf_lbl.bold = True
            r_inf_lbl.font.size = Pt(9)
            p_desc.add_run(f"{item['inferensi']}\n").font.size = Pt(9)

            r_q = p_desc.add_run(f"Evaluasi: {item['pertanyaan']}")
            r_q.italic = True
            r_q.font.size = Pt(9)
            r_q.font.color.rgb = SECONDARY

            # Alternating row background for readability
            if row_idx % 2 == 0:
                for c_idx in range(8):
                    set_cell_background(row_cells[c_idx], "F7F9F7")

    # Data Items
    g1_items = [
        {
            "no": 1,
            "title": "Eskalasi Biaya Bahan",
            "code": "CostEscalation",
            "premis": "Pertumbuhan HPP bulan berjalan melampaui pertumbuhan omzet penjualan (ΔCOGS > ΔOmzet).",
            "inferensi": "Sistem menyimpulkan adanya kenaikan harga beli bahan baku dari pemasok atau pergeseran menu penjualan ke produk margin tipis (product mix shift).",
            "pertanyaan": "Apakah perbandingan laju pertumbuhan HPP vs Omzet ini valid sebagai indikator dini inefisiensi produksi?"
        },
        {
            "no": 2,
            "title": "Konjungsi Tekanan Margin",
            "code": "MarginPressure",
            "premis": "Gross Profit Margin turun di bawah batas historisnya DAN Pertumbuhan HPP lebih cepat dari omzet.",
            "inferensi": "Sistem tidak memvonis hanya karena margin turun sesaat (misal promo/diskon), melainkan mewajibkan adanya lonjakan HPP untuk memastikan tekanan bersifat struktural.",
            "pertanyaan": "Apakah pemodelan dua kondisi simultan (konjungsi) ini tepat mencegah vonis keliru?"
        },
        {
            "no": 3,
            "title": "Tekanan Beban Operasional",
            "code": "OPEXPressure",
            "premis": "Laju pertumbuhan total OPEX (pegawai, utilitas, toko) lebih cepat daripada laju pertumbuhan omzet (ΔOPEX > ΔOmzet).",
            "inferensi": "Sistem menyimpulkan terjadinya pembengkakan beban operasional (overhead cost creep) yang tidak proporsional dengan skala penjualan usaha.",
            "pertanyaan": "Apakah perbandingan pertumbuhan beban operasional terhadap omzet ini tepat secara manajerial?"
        },
        {
            "no": 4,
            "title": "Evaluasi Efisiensi Pemasaran",
            "code": "MarketingEfficiencyReview",
            "premis": "Pertumbuhan belanja iklan/pemasaran/promo ojol melampaui pertumbuhan omzet (ΔMarketing > ΔOmzet).",
            "inferensi": "Sistem merekomendasikan audit efektivitas return on ad spend (bukan memvonis iklan sia-sia, melainkan evaluasi konversi penjualan).",
            "pertanyaan": "Apakah kesimpulan evaluatif ini wajar dan membangun bagi pengambilan keputusan pemilik?"
        },
        {
            "no": 5,
            "title": "Tekanan Laba Bersih",
            "code": "ProfitPressure",
            "premis": "Net Profit Margin berada di bawah ambang batas toleransi historis usahanya sendiri (Moving Average 3 bulan).",
            "inferensi": "Sistem mendeteksi kasus 'omzet tetap/flat, namun laba bersih anjlok' akibat tekanan beban di lini tengah.",
            "pertanyaan": "Apakah penggunaan ambang batas historis sendiri (own-history baseline) sudah realistis untuk UMKM?"
        }
    ]

    g2_items = [
        {
            "no": 6,
            "title": "Jebakan Kas Laba / Ilusi Akrual",
            "code": "ProfitCashGap",
            "premis": "Laba Bersih positif (Net Profit > 0), namun saldo kas riil mengalami penurunan (ΔKas < 0).",
            "inferensi": "Sistem menyimpulkan kas keluar bukan lewat beban operasional, melainkan lewat pos non-beban: penarikan prive pemilik, belanja aset tetap modal, atau cicilan pokok utang.",
            "pertanyaan": "Apakah aturan ini tepat membongkar ilusi 'usaha untung di pembukuan tapi uang kas habis'?"
        },
        {
            "no": 7,
            "title": "Tekanan Kas Akibat Prive",
            "code": "OwnerDrawLiquidityPressure",
            "premis": "Prive naik dibanding bulan lalu DAN Saldo kas turun DAN Total prive melebihi Arus Kas Operasional (Prive > OCF).",
            "inferensi": "Sistem menyimpulkan penarikan dana pribadi pemilik telah menggerogoti modal kerja dan melampaui kemampuan kas yang dihasilkan operasional.",
            "pertanyaan": "Apakah perbandingan Prive vs Operating Cash Flow ini valid mengidentifikasi kanibalisasi kas?"
        },
        {
            "no": 8,
            "title": "Ketahanan Kas Kritis",
            "code": "LiquidityCritical",
            "premis": "Saldo kas sedang tren menurun DAN estimasi Cash Runway (Kas & Bank / Rata-rata beban operasional bulanan) < 2,0 bulan (60 hari).",
            "inferensi": "Sistem menetapkan kondisi bahaya likuiditas jangka pendek (Basic Defense Interval di zona merah).",
            "pertanyaan": "Apakah batas cadangan kas minimum 2 bulan ini wajar sebagai batas waspada likuiditas F&B?"
        }
    ]

    g3_items = [
        {
            "no": 9,
            "title": "Defisit Modal / Insolvensi Teknis",
            "code": "NegativeEquityState",
            "premis": "Total Liabilitas melebihi Total Aset (Nilai Ekuitas Tercatat < 0).",
            "inferensi": "Sistem melabeli kondisi ini sebagai defisit modal akumulasi / technically insolvent, dan secara etis menolak vonis hukum 'bangkrut/pailit'.",
            "pertanyaan": "Apakah pembatasan istilah teknis akuntansi ini sudah tepat, aman, dan etis secara hukum?"
        },
        {
            "no": 10,
            "title": "Krisis Komplikasi Multidimensi",
            "code": "MultidimensionalDistress",
            "premis": "Terjadi irisan simultan antara MarginPressure ⊓ OPEXPressure ⊓ LiquidityPressure pada periode yang sama.",
            "inferensi": "Sistem menyimpulkan entitas mengalami krisis akut lintas dimensi yang memerlukan restrukturisasi menyeluruh (harga menu + efisiensi toko + penyelamatan kas).",
            "pertanyaan": "Apakah sintesis irisan 3 pilar krisis ini valid menggambarkan kondisi distres finansial akut?"
        },
        {
            "no": 11,
            "title": "Status Entitas Bisnis",
            "code": "DistressedBusiness",
            "premis": "Entitas bisnis yang kondisi bulan berjalannya terbukti memiliki status kritis (NegativeEquityState ATAU LiquidityCritical).",
            "inferensi": "Sistem menaikkan status hierarkis entitas bisnis menjadi Distressed Business (peringatan tingkat bisnis).",
            "pertanyaan": "Apakah tepat mengaitkan status bisnis kritis langsung pada risiko insolvensi modal atau gagal bayar kas?"
        }
    ]

    g4_items = [
        {
            "no": 12,
            "title": "Tekanan Margin Kronis / Persisten",
            "code": "PersistentMarginPressure",
            "premis": "Terdeteksi MarginPressure bulan ini DAN pada bulan sebelumnya juga mengalami MarginPressure (relasi temporal comparedWith).",
            "inferensi": "Sistem menyimpulkan kenaikan biaya bukan anomali musiman satu kali (one-off), melainkan masalah kronis berulang selama 2 bulan berturut-turut.",
            "pertanyaan": "Apakah penalaran runtun waktu multi-periode ini bernilai diagnostik tinggi untuk evaluasi bisnis?"
        },
        {
            "no": 13,
            "title": "Pelacak Biaya Terbesar (Cost Driver)",
            "code": "F10_CostDriver",
            "premis": "Kategori beban yang pertumbuhannya melampaui omzet DAN menjadi penyumbang terbesar penurunan laba (profit bridge analysis).",
            "inferensi": "Sistem secara objektif menunjuk kategori beban mana yang menjadi akar masalah utama (misal: Bahan Baku atau Gaji Barista) untuk diaudit pertama kali.",
            "pertanyaan": "Apakah penentuan fokus investigasi berbasis kontributor laba terbesar ini tepat sasaran?"
        },
        {
            "no": 14,
            "title": "Prinsip Ketiadaan Data Historis",
            "code": "Open-World Assumption",
            "premis": "UMKM baru beroperasi 1 bulan sehingga belum memiliki data pembanding bulan sebelumnya.",
            "inferensi": "Sistem tidak menyimpulkan 'Bisnis Sehat' secara gegabah (absence of evidence is not evidence of absence), melainkan mengembalikan status DATA_TIDAK_CUKUP.",
            "pertanyaan": "Apakah pendekatan ini tepat mencegah kesimpulan palsu (false-positive) bahwa bisnis sehat?"
        }
    ]

    build_eval_table(g1_items, "1. KELOMPOK INFERENSI PROFITABILITAS & TEKANAN BEBAN (Cost Creep & Margin Compression)")
    build_eval_table(g2_items, "2. KELOMPOK INFERENSI MANAJEMEN LIKUIDITAS & JEBAKAN KAS (Cash Flow & Liquidity Distortions)")
    build_eval_table(g3_items, "3. KELOMPOK INFERENSI SOLVABILITAS & KRISIS BISNIS (Solvency & Structural Distress)")
    build_eval_table(g4_items, "4. KELOMPOK INFERENSI TEMPORAL, AKAR MASALAH, & KELENGKAPAN DATA")

    # Section D: Rekomendasi Ambang Batas Parameter
    h_d = doc.add_paragraph()
    h_d.paragraph_format.space_before = Pt(14)
    h_d.paragraph_format.space_after = Pt(4)
    r_hd = h_d.add_run("D. EVALUASI AMBANG BATAS PARAMETER KEBIJAKAN (POLICY THRESHOLDS)")
    r_hd.bold = True
    r_hd.font.size = Pt(11)
    r_hd.font.color.rgb = PRIMARY

    p_d1 = doc.add_paragraph()
    p_d1.paragraph_format.space_before = Pt(2)
    p_d1.paragraph_format.space_after = Pt(4)
    p_d1.add_run("1. Ambang Batas Cash Runway Minimum (saat ini diset: 2,0 bulan / 60 hari kebutuhan operasional):\n").bold = True
    p_d1.add_run("    • Saran nilai ambang batas ideal menurut Bapak/Ibu: .................... bulan.\n")
    p_d1.add_run("    • Alasan pertimbangan profesional: ..............................................................................................................................\n")
    p_d1.add_run("      ....................................................................................................................................................................................")

    p_d2 = doc.add_paragraph()
    p_d2.paragraph_format.space_before = Pt(4)
    p_d2.paragraph_format.space_after = Pt(4)
    p_d2.add_run("2. Batas Penurunan Gross Margin (saat ini diset berbasis rata-rata bergerak 3 bulan terakhir usahanya sendiri):\n").bold = True
    p_d2.add_run("    • Tanggapan pakar terhadap metode baseline bergerak sendiri vs batas persentase statis:\n")
    p_d2.add_run("      ....................................................................................................................................................................................\n")
    p_d2.add_run("      ....................................................................................................................................................................................")

    # Section E: Kesimpulan Kelayakan Model & Tanda Tangan
    h_e = doc.add_paragraph()
    h_e.paragraph_format.space_before = Pt(12)
    h_e.paragraph_format.space_after = Pt(4)
    r_he = h_e.add_run("E. KESIMPULAN KELAYAKAN MODEL INFERENSI & PENGESAHAN")
    r_he.bold = True
    r_he.font.size = Pt(11)
    r_he.font.color.rgb = PRIMARY

    p_conc = doc.add_paragraph()
    p_conc.paragraph_format.space_before = Pt(2)
    p_conc.paragraph_format.space_after = Pt(6)
    p_conc.add_run(
        "Berdasarkan hasil penelaahan menyeluruh terhadap aturan inferensi di atas, model penalaran sistem pakar RuangUsaha dinyatakan:\n"
        "[   ]  LAYAK DIGUNAKAN tanpa revisi.\n"
        "[   ]  LAYAK DIGUNAKAN dengan revisi ringan (sesuai catatan pada nomor: ....................................................).\n"
        "[   ]  BELUM LAYAK DIGUNAKAN, memerlukan perbaikan mendasar pada nomor: ..............................................."
    )

    p_sig = doc.add_paragraph()
    p_sig.paragraph_format.space_before = Pt(14)
    p_sig.paragraph_format.space_after = Pt(0)
    p_sig.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    p_sig.add_run("............................, ......................................... 2026\nAhli / Validator Akuntansi,\n\n\n\n\n\n( ........................................................................... )\nNIP/NIDN/No. Register: .......................................")

    filename = "Kuesioner_Validasi_Logika_Inferensi_Akuntansi_RuangUsaha.docx"
    doc.save(filename)
    print(f"OK successfully generated {filename}")

if __name__ == "__main__":
    create_questionnaire_docx()
