import base64
import html
from pathlib import Path

import streamlit as st
import numpy as np
import pandas as pd

# ---------------------------------------------------------
# SAYFA YAPILANDIRMASI
# ---------------------------------------------------------
PROJECT_DIR = Path(__file__).parent

st.set_page_config(
    page_title="Astroloji Veri Analizi & Burç Uyumu",
    page_icon=str(PROJECT_DIR / "icons" / "horoscope.png"),
    layout="wide"
)

st.markdown(
    """
    <style>
    :root {
        --astro-ink: #1b302c;
        --astro-muted: #61736e;
        --astro-teal: #17635b;
        --astro-teal-deep: #124a45;
        --astro-gold: #c59a42;
        --astro-coral: #bf6d5d;
        --astro-line: #d7e2dc;
        --astro-paper: #ffffff;
    }

    [data-testid="stAppViewContainer"] {
        color: var(--astro-ink);
        background: linear-gradient(125deg, #f1f6f2 0%, #f8f6ed 54%, #edf5f3 100%);
    }

    [data-testid="stHeader"] {
        background: rgba(241, 246, 242, 0.82);
    }

    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #e6f0e9 0%, #edf1e8 100%);
        border-right: 1px solid var(--astro-line);
    }

    h1, h2, h3 {
        color: var(--astro-ink);
    }

    h1 {
        padding-bottom: 0.45rem;
        border-bottom: 1px solid var(--astro-line);
    }

    [data-testid="stSidebar"] h2,
    [data-testid="stSidebar"] h3 {
        color: var(--astro-teal-deep);
    }

    [data-testid="stTabs"] [role="tab"] {
        color: var(--astro-muted);
        border-radius: 6px 6px 0 0;
    }

    [data-testid="stTabs"] [role="tab"][aria-selected="true"] {
        color: var(--astro-teal-deep);
        border-bottom-color: var(--astro-gold);
    }

    [data-testid="stTabs"] [data-baseweb="tab-highlight"] {
        background-color: var(--astro-gold);
    }

    button[kind="primary"],
    [data-testid="stFormSubmitButton"] button {
        color: #ffffff !important;
        background: var(--astro-teal) !important;
        border: 1px solid var(--astro-teal) !important;
        border-radius: 6px;
        transition: background-color 140ms ease, border-color 140ms ease;
    }

    button[kind="primary"]:hover,
    [data-testid="stFormSubmitButton"] button:hover {
        color: #ffffff !important;
        background: var(--astro-teal-deep) !important;
        border-color: var(--astro-gold) !important;
    }

    [data-testid="stMetric"] {
        padding: 0.9rem 1rem;
        background: rgba(255, 255, 255, 0.88);
        border: 1px solid var(--astro-line);
        border-top: 3px solid var(--astro-gold);
        border-radius: 8px;
    }

    [data-testid="stMetricLabel"] {
        color: var(--astro-muted);
    }

    [data-testid="stMetricValue"] {
        color: var(--astro-teal-deep);
    }

    .zodiac-card {
        position: relative;
        min-height: 112px;
        overflow: hidden;
        padding: 1rem 1.1rem;
        background: linear-gradient(135deg, rgba(255, 255, 255, 0.98), rgba(235, 244, 238, 0.94));
        border: 1px solid var(--astro-line);
        border-left: 3px solid var(--astro-gold);
        border-radius: 10px;
        box-shadow: 0 3px 12px rgba(27, 48, 44, 0.06);
    }

    .zodiac-card::after {
        position: absolute;
        top: 50%;
        right: 0.65rem;
        width: 88px;
        height: 88px;
        background-image: var(--zodiac-icon);
        background-repeat: no-repeat;
        background-position: center;
        background-size: contain;
        opacity: 0.12;
        content: "";
        transform: translateY(-50%);
        pointer-events: none;
    }

    .zodiac-card__content {
        position: relative;
        z-index: 1;
    }

    .zodiac-card__label {
        margin-bottom: 0.25rem;
        color: var(--astro-muted);
        font-size: 0.7rem;
        font-weight: 700;
        letter-spacing: 0.08em;
    }

    .zodiac-card__name {
        color: var(--astro-teal-deep);
        font-size: 1.25rem;
        font-weight: 700;
    }

    .zodiac-card__score {
        margin-top: 0.3rem;
        color: var(--astro-muted);
        font-size: 0.85rem;
    }

    .zodiac-card__score strong {
        color: var(--astro-teal);
    }

    .zodiac-summary-card {
        position: relative;
        box-sizing: border-box;
        min-height: 168px;
        overflow: hidden;
        padding: 1.15rem 1.25rem;
        background: linear-gradient(135deg, rgba(255, 255, 255, 0.98), rgba(235, 244, 238, 0.94));
        border: 1px solid var(--astro-line);
        border-top: 3px solid var(--astro-gold);
        border-radius: 10px;
        box-shadow: 0 3px 12px rgba(27, 48, 44, 0.06);
    }

    .zodiac-summary-card::after {
        position: absolute;
        inset: 0;
        background-image: var(--zodiac-icons);
        background-repeat: no-repeat;
        background-position: var(--zodiac-icon-positions, right 0.8rem center);
        background-size: var(--zodiac-icon-sizes, 78px 78px);
        opacity: 0.12;
        content: "";
        pointer-events: none;
    }

    .zodiac-summary-card__content {
        position: relative;
        z-index: 1;
    }

    .zodiac-summary-card__label {
        color: var(--astro-muted);
        font-size: 0.9rem;
    }

    .zodiac-summary-card__value {
        margin: 0.4rem 0 0.65rem;
        color: var(--astro-teal-deep);
        font-size: 2.25rem;
        line-height: 1.15;
    }

    .zodiac-summary-card__caption {
        display: inline-block;
        padding: 0.2rem 0.55rem;
        color: var(--astro-teal);
        background: rgba(235, 248, 242, 0.92);
        border-radius: 999px;
        font-size: 0.82rem;
        white-space: nowrap;
    }

    [data-testid="stForm"] {
        padding: 1rem;
        background: rgba(255, 255, 255, 0.72);
        border: 1px solid var(--astro-line);
        border-radius: 8px;
    }

    [data-baseweb="input"] input:focus,
    [data-baseweb="select"] > div:focus-within {
        border-color: var(--astro-teal) !important;
        box-shadow: 0 0 0 1px var(--astro-teal) !important;
    }

    [data-testid="stNumberInput"] input,
    [data-testid="stDateInput"] input,
    [data-baseweb="select"] > div {
        color: var(--astro-ink) !important;
        background-color: var(--astro-paper) !important;
        border-color: var(--astro-line) !important;
    }

    [data-testid="stWidgetLabel"] p,
    [data-testid="stCaptionContainer"] {
        color: var(--astro-muted) !important;
    }

    [data-testid="stAlert"] {
        border-radius: 6px;
    }

    [data-testid="stDataFrame"] {
        border: 1px solid var(--astro-line);
        border-radius: 8px;
        overflow: hidden;
    }

    hr {
        border-color: var(--astro-line);
    }
    </style>
    """,
    unsafe_allow_html=True
)

SEED_MIN = 0
SEED_MAX = 2**32 - 1
SAMPLE_MIN = 120
SAMPLE_MAX = 1_000_000
DEFAULT_SEED = 42
DEFAULT_SAMPLE = 100000

# ---------------------------------------------------------
# VERİ VE MATRİS HAZIRLIĞI (ÖNBELLEKLEME İLE HIZLI ÇALIŞMA)
# ---------------------------------------------------------
@st.cache_data
def verileri_hazirla(seed, sample):
    rng = np.random.default_rng(seed)
    n_kayit = sample
    isimler = [f"Kullanici_{i+1}" for i in range(n_kayit)]

    baslangic_tarihi = np.datetime64("1995-01-01")
    gun_farki = rng.integers(0, 3650, size=n_kayit)
    dogum_tarihleri = baslangic_tarihi + gun_farki

    df = pd.DataFrame({
        "Kullanici": isimler,
        "Dogum_Tarihi": pd.to_datetime(dogum_tarihleri)
    })

    burclar = [
        "Koç", "Boğa", "İkizler", "Yengeç", "Aslan", "Başak",
        "Terazi", "Akrep", "Yay", "Oğlak", "Kova", "Balık"
    ]

    element_haritasi = {
        "Koç": "Ateş", "Aslan": "Ateş", "Yay": "Ateş",
        "Boğa": "Toprak", "Başak": "Toprak", "Oğlak": "Toprak",
        "İkizler": "Hava", "Terazi": "Hava", "Kova": "Hava",
        "Yengeç": "Su", "Akrep": "Su", "Balık": "Su"
    }

    nitelik_haritasi = {
        "Koç": "Öncü", "Yengeç": "Öncü", "Terazi": "Öncü", "Oğlak": "Öncü",
        "Boğa": "Sabit", "Aslan": "Sabit", "Akrep": "Sabit", "Kova": "Sabit",
        "İkizler": "Değişken", "Başak": "Değişken", "Yay": "Değişken", "Balık": "Değişken"
    }

    def burc_bul(tarih):
        gun, ay = tarih.day, tarih.month
        if (ay == 3 and gun >= 21) or (ay == 4 and gun <= 19): return "Koç"
        elif (ay == 4 and gun >= 20) or (ay == 5 and gun <= 20): return "Boğa"
        elif (ay == 5 and gun >= 21) or (ay == 6 and gun <= 20): return "İkizler"
        elif (ay == 6 and gun >= 21) or (ay == 7 and gun <= 22): return "Yengeç"
        elif (ay == 7 and gun >= 23) or (ay == 8 and gun <= 22): return "Aslan"
        elif (ay == 8 and gun >= 23) or (ay == 9 and gun <= 22): return "Başak"
        elif (ay == 9 and gun >= 23) or (ay == 10 and gun <= 22): return "Terazi"
        elif (ay == 10 and gun >= 23) or (ay == 11 and gun <= 21): return "Akrep"
        elif (ay == 11 and gun >= 22) or (ay == 12 and gun <= 21): return "Yay"
        elif (ay == 12 and gun >= 22) or (ay == 1 and gun <= 19): return "Oğlak"
        elif (ay == 1 and gun >= 20) or (ay == 2 and gun <= 18): return "Kova"
        else: return "Balık"

    df["Burc"] = df["Dogum_Tarihi"].apply(burc_bul)
    df["Element"] = df["Burc"].map(element_haritasi)
    df["Nitelik"] = df["Burc"].map(nitelik_haritasi)

    element_ilgi_etkisi = {"Ateş": 10, "Toprak": -4, "Hava": 6, "Su": 0}
    nitelik_ilgi_etkisi = {"Öncü": 4, "Sabit": 0, "Değişken": -3}
    ilgi_ortalama = (
        68
        + df["Element"].map(element_ilgi_etkisi)
        + df["Nitelik"].map(nitelik_ilgi_etkisi)
    )
    df["Ilgi_Skoru"] = np.clip(
        np.round(rng.normal(ilgi_ortalama, 4.0)), 40, 99
    ).astype(int)

    element_okuma_etkisi = {"Ateş": -2.0, "Toprak": 2.0, "Hava": 1.0, "Su": 0.5}
    nitelik_okuma_etkisi = {"Öncü": 1.5, "Sabit": 2.0, "Değişken": -1.5}
    okuma_ortalama = (
        12.5
        + df["Element"].map(element_okuma_etkisi)
        + df["Nitelik"].map(nitelik_okuma_etkisi)
    )
    df["Gunluk_Okuma_Dk"] = np.clip(
        np.round(rng.normal(okuma_ortalama, 1.5), 1), 1.0, 30.0
    )

    burc_ozellik_ortalamalari = pd.DataFrame({
        "Haftalik_Spor_Dk": [240, 150, 180, 120, 225, 195, 165, 180, 255, 210, 150, 135],
        "Uyku_Saati": [7.0, 8.0, 6.8, 7.8, 7.2, 7.4, 7.5, 7.0, 7.3, 7.1, 6.9, 7.8],
        "Sosyal_Etkinlik_Sayisi": [9, 5, 10, 5, 9, 6, 9, 5, 11, 4, 8, 6],
        "Stres_Skoru": [58, 38, 53, 49, 46, 42, 45, 62, 51, 50, 47, 55],
        "Yaraticilik_Skoru": [74, 62, 85, 70, 83, 78, 80, 82, 87, 66, 91, 88]
    }, index=burclar)

    haftalik_spor_ortalamasi = df["Burc"].map(burc_ozellik_ortalamalari["Haftalik_Spor_Dk"])
    uyku_ortalamasi = df["Burc"].map(burc_ozellik_ortalamalari["Uyku_Saati"])
    sosyal_etkinlik_ortalamasi = df["Burc"].map(burc_ozellik_ortalamalari["Sosyal_Etkinlik_Sayisi"])
    stres_ortalamasi = df["Burc"].map(burc_ozellik_ortalamalari["Stres_Skoru"])
    yaraticilik_ortalamasi = df["Burc"].map(burc_ozellik_ortalamalari["Yaraticilik_Skoru"])

    df["Haftalik_Spor_Dk"] = np.clip(
        np.round(rng.normal(haftalik_spor_ortalamasi, 14.0), 1), 0, 420
    )
    df["Uyku_Saati"] = np.clip(
        np.round(rng.normal(uyku_ortalamasi, 0.3), 1), 4, 12
    )
    df["Sosyal_Etkinlik_Sayisi"] = np.clip(
        np.rint(rng.normal(sosyal_etkinlik_ortalamasi, 1.0)), 0, 20
    ).astype(int)
    df["Stres_Skoru"] = np.clip(
        np.rint(rng.normal(stres_ortalamasi, 4.0)), 0, 100
    ).astype(int)
    df["Yaraticilik_Skoru"] = np.clip(
        np.rint(rng.normal(yaraticilik_ortalamasi, 4.0)), 0, 100
    ).astype(int)

    ozellik_araliklari = {
        "Gunluk_Okuma_Dk": (1.0, 30.0),
        "Ilgi_Skoru": (40.0, 99.0),
        "Haftalik_Spor_Dk": (0.0, 420.0),
        "Uyku_Saati": (4.0, 12.0),
        "Sosyal_Etkinlik_Sayisi": (0.0, 20.0),
        "Stres_Skoru": (0.0, 100.0),
        "Yaraticilik_Skoru": (0.0, 100.0)
    }
    profil_sutunlari = list(ozellik_araliklari)
    burc_profilleri = df.groupby("Burc")[profil_sutunlari].mean().reindex(burclar)
    burc_profilleri = burc_profilleri.fillna(df[profil_sutunlari].mean())

    alt_sinirlar = np.array([aralik[0] for aralik in ozellik_araliklari.values()])
    ust_sinirlar = np.array([aralik[1] for aralik in ozellik_araliklari.values()])
    profiller_normalize = (
        burc_profilleri.to_numpy() - alt_sinirlar
    ) / (ust_sinirlar - alt_sinirlar)
    ortalama_fark = np.abs(
        profiller_normalize[:, np.newaxis, :] - profiller_normalize[np.newaxis, :, :]
    ).mean(axis=2)
    burc_uyum_matrisi = np.rint(
        np.clip((1 - ortalama_fark) * 100, 0, 100)
    ).astype(int)

    burc_uyum_df = pd.DataFrame(burc_uyum_matrisi, index=burclar, columns=burclar)

    # Köşegen hariç ortalama uyum skoru
    maske = ~np.eye(12, dtype=bool)
    ort_uyum = pd.Series(
        np.nanmean(np.where(maske, burc_uyum_matrisi, np.nan), axis=1),
        index=burclar
    ).round(2)

    df["Burc_Genel_Uyum_Ort"] = df["Burc"].map(ort_uyum)

    return df, burclar, element_haritasi, nitelik_haritasi, burc_uyum_df, ort_uyum, burc_profilleri

def tam_sayi_aralikta_mi(deger, minimum, maksimum):
    try:
        sayi = int(deger)
    except (TypeError, ValueError, OverflowError):
        return False
    return deger == sayi and minimum <= sayi <= maksimum

st.session_state.setdefault("aktif_seed", DEFAULT_SEED)
st.session_state.setdefault("aktif_sample", DEFAULT_SAMPLE)

with st.sidebar:
    st.header("Veri Ayarları")
    with st.form("veri_ayarlari"):
        seed = st.number_input(
            "Seed",
            value=st.session_state["aktif_seed"],
            step=1,
            format="%d"
        )
        sample = st.number_input(
            "Örnek kayıt sayısı",
            value=st.session_state["aktif_sample"],
            step=1000,
            format="%d"
        )
        ayarlar_gonderildi = st.form_submit_button(
            "Kaydet",
            type="primary",
            width="stretch"
        )

ayarlar_kaydedildi = False
if ayarlar_gonderildi:
    if not tam_sayi_aralikta_mi(seed, SEED_MIN, SEED_MAX):
        st.sidebar.error(f"Seed {SEED_MIN} ile {SEED_MAX} arasında bir tam sayı olmalıdır.")
    elif not tam_sayi_aralikta_mi(sample, SAMPLE_MIN, SAMPLE_MAX):
        st.sidebar.error(f"Örnek kayıt sayısı {SAMPLE_MIN} ile {SAMPLE_MAX} arasında olmalıdır.")
    else:
        st.session_state["aktif_seed"] = int(seed)
        st.session_state["aktif_sample"] = int(sample)
        ayarlar_kaydedildi = True

df, burclar, element_haritasi, nitelik_haritasi, burc_uyum_df, ort_uyum, burc_profilleri = verileri_hazirla(
    seed=st.session_state["aktif_seed"],
    sample=st.session_state["aktif_sample"]
)
kayit_sayisi = len(df)

if ayarlar_kaydedildi:
    st.sidebar.success(
        f"Veri seti yenilendi: {kayit_sayisi} kayıt "
        f"(seed {st.session_state['aktif_seed']})."
    )

def tarih_to_burc(tarih):
    gun, ay = tarih.day, tarih.month
    if (ay == 3 and gun >= 21) or (ay == 4 and gun <= 19): return "Koç"
    elif (ay == 4 and gun >= 20) or (ay == 5 and gun <= 20): return "Boğa"
    elif (ay == 5 and gun >= 21) or (ay == 6 and gun <= 20): return "İkizler"
    elif (ay == 6 and gun >= 21) or (ay == 7 and gun <= 22): return "Yengeç"
    elif (ay == 7 and gun >= 23) or (ay == 8 and gun <= 22): return "Aslan"
    elif (ay == 8 and gun >= 23) or (ay == 9 and gun <= 22): return "Başak"
    elif (ay == 9 and gun >= 23) or (ay == 10 and gun <= 22): return "Terazi"
    elif (ay == 10 and gun >= 23) or (ay == 11 and gun <= 21): return "Akrep"
    elif (ay == 11 and gun >= 22) or (ay == 12 and gun <= 21): return "Yay"
    elif (ay == 12 and gun >= 22) or (ay == 1 and gun <= 19): return "Oğlak"
    elif (ay == 1 and gun >= 20) or (ay == 2 and gun <= 18): return "Kova"
    else: return "Balık"

def yorum_getir(skor):
    if skor >= 94:
        return "Çok Yüksek Uyum", "Doğal bir çekim, güçlü iletişim ve ortak yaşam ritmi.", "success"
    elif skor >= 85:
        return "Yüksek Uyum", "Birbirini tamamlayan enerjiler ve keyifli bir denge.", "info"
    elif skor >= 75:
        return "Orta Düzey Uyum", "Ortak noktalar var ancak zaman zaman çaba ve anlayış gerektirir.", "warning"
    else:
        return "Zorlayıcı Uyum", "Farklı bakış açıları ve mizaçlar nedeniyle sabır isteyen eşleşme.", "error"

BURC_IKONLARI = {
    "Koç": "aries",
    "Boğa": "taurus",
    "İkizler": "gemini",
    "Yengeç": "cancer",
    "Aslan": "leo",
    "Başak": "virgo",
    "Terazi": "libra",
    "Akrep": "scorpio",
    "Yay": "sagittarius",
    "Oğlak": "capricorn",
    "Kova": "aquarius",
    "Balık": "pisces"
}

def burc_ikonu_data_uri(burc):
    ikon_yolu = PROJECT_DIR / "icons" / "zodiacs" / f"{BURC_IKONLARI[burc]}.svg"
    svg = ikon_yolu.read_text(encoding="utf-8").replace("currentColor", "#17635b")
    ikon_base64 = base64.b64encode(svg.encode("utf-8")).decode("ascii")
    return f"url('data:image/svg+xml;base64,{ikon_base64}')"

# ---------------------------------------------------------
# ARAYÜZ BAŞLIĞI VE SEKMELER
# ---------------------------------------------------------
st.title(":material/planet: Astro-Match")
st.markdown("NumPy 12x12 uyum matrisi ve Pandas veri analizi motoruyla çalışan etkileşimli burç uyum uygulaması.")

sekme1, sekme2, sekme3 = st.tabs([
    ":material/join_inner: Burç Uyumu Hesapla",
    ":material/bar_chart: Veri Seti & İstatistikler",
    ":material/grid_view: 12x12 Uyum Matrisi"
])

# ---------------------------------------------------------
# SEKME 1: BURÇ UYUMU HESAPLAMA ARACI
# ---------------------------------------------------------
with sekme1:
    st.subheader("İki Kişi Arasındaki Astrolojik Uyumu Ölçün")
    
    sorgu_tipi = st.radio(
        "Nasıl sorgulamak istersiniz?",
        ["Doğum Tarihi ile Hesapla", "Doğrudan Burç Seçerek Hesapla"],
        horizontal=True
    )

    col1, col2 = st.columns(2)

    if sorgu_tipi == "Doğum Tarihi ile Hesapla":
        with col1:
            t1 = st.date_input("1. Kişinin Doğum Tarihi", value=pd.to_datetime("2003-09-12"), min_value=pd.to_datetime("1950-01-01"))
            b1 = tarih_to_burc(t1)
        with col2:
            t2 = st.date_input("2. Kişinin Doğum Tarihi", value=pd.to_datetime("2001-05-15"), min_value=pd.to_datetime("1950-01-01"))
            b2 = tarih_to_burc(t2)
    else:
        with col1:
            b1 = st.selectbox("1. Kişinin Burcu", burclar, index=5) # Varsayılan: Başak
        with col2:
            b2 = st.selectbox("2. Kişinin Burcu", burclar, index=1) # Varsayılan: Boğa

    if st.button(
        "Uyumu Hesapla",
        type="primary",
        icon=":material/auto_awesome:",
        use_container_width=True
    ):
        e1, e2 = element_haritasi[b1], element_haritasi[b2]
        n1, n2 = nitelik_haritasi[b1], nitelik_haritasi[b2]
        skor = int(burc_uyum_df.loc[b1, b2])
        baslik, aciklama, durum = yorum_getir(skor)

        st.divider()

        # Özet Metrik Kartları
        m1, m2, m3 = st.columns(3)
        ozet_kartlari = [
            (m1, "1. Taraf", b1, f"↑ {e1} • {n1}", (b1,)),
            (m2, "2. Taraf", b2, f"↑ {e2} • {n2}", (b2,)),
            (m3, "Uyum Skoru", f"%{skor}", f"↑ {baslik}", ())
        ]
        for sutun, etiket, deger, alt_bilgi, burclar in ozet_kartlari:
            stil = ""
            if burclar:
                ikonlar = ", ".join(burc_ikonu_data_uri(burc) for burc in burclar)
                stil = f"--zodiac-icons: {ikonlar};"
            if len(burclar) == 2:
                stil = (
                    f"--zodiac-icons: {ikonlar}; "
                    "--zodiac-icon-positions: right 0.5rem center, right 4.1rem center; "
                    "--zodiac-icon-sizes: 58px 58px, 58px 58px;"
                )
            sutun.markdown(
                f"""
                <div class="zodiac-summary-card"
                     style="{stil}"
                     role="group"
                     aria-label="{html.escape(etiket)}: {html.escape(deger)}, {html.escape(alt_bilgi)}">
                    <div class="zodiac-summary-card__content">
                        <div class="zodiac-summary-card__label">{html.escape(etiket)}</div>
                        <div class="zodiac-summary-card__value">{html.escape(deger)}</div>
                        <div class="zodiac-summary-card__caption">{html.escape(alt_bilgi)}</div>
                    </div>
                </div>
                """,
                unsafe_allow_html=True
            )

        # İlerleme Çubuğu ve Analiz Kutusu
        st.progress(skor / 100)
        getattr(st, durum)(f"**{baslik}:** {aciklama}")

        kisi_profilleri = pd.DataFrame(
            [burc_profilleri.loc[b1], burc_profilleri.loc[b2]],
            index=[f"1. Kişi ({b1})", f"2. Kişi ({b2})"]
        ).rename(columns={
            "Gunluk_Okuma_Dk": "Günlük Okuma (dk)",
            "Ilgi_Skoru": "İlgi Skoru",
            "Haftalik_Spor_Dk": "Haftalık Spor (dk)",
            "Uyku_Saati": "Uyku (saat)",
            "Sosyal_Etkinlik_Sayisi": "Aylık Sosyal Etkinlik",
            "Stres_Skoru": "Stres Skoru",
            "Yaraticilik_Skoru": "Yaratıcılık Skoru"
        })
        st.markdown("#### Hesaplamada Kullanılan Burç Profilleri")
        st.dataframe(kisi_profilleri, use_container_width=True)
        st.caption("Uyum, bu ortalamaların kendi ölçüm aralıklarında normalize edilmiş benzerliğidir. Profil değerleri sentetik ve demo amaçlıdır.")

        # En Uyumlu 3 Burç Önerisi
        st.markdown(f"#### {b1} Burcu İçin En Uyumlu İlk 3 Burç")
        en_iyiler = burc_uyum_df[b1].drop(b1).nlargest(3)
        c_top1, c_top2, c_top3 = st.columns(3)
        for sutun, (burc_adi, puan) in zip([c_top1, c_top2, c_top3], en_iyiler.items()):
            ikon = burc_ikonu_data_uri(burc_adi)
            sutun.markdown(
                f"""
                <div class="zodiac-card" style="--zodiac-icon: {ikon};"
                     role="group" aria-label="{html.escape(burc_adi)} burcu, uyum %{puan}">
                    <div class="zodiac-card__content">
                        <div class="zodiac-card__label">ÖNERİLEN BURÇ</div>
                        <div class="zodiac-card__name">{html.escape(burc_adi)}</div>
                        <div class="zodiac-card__score">
                            Uyum <strong>%{puan}</strong> · {html.escape(element_haritasi[burc_adi])}
                        </div>
                    </div>
                </div>
                """,
                unsafe_allow_html=True
            )

# ---------------------------------------------------------
# SEKME 2: VERİ SETİ & PANDAS İSTATİSTİKLERİ
# ---------------------------------------------------------
with sekme2:
    st.subheader(f"{kayit_sayisi} Kullanıcılık Örnek Veri Seti Analizi")
    
    # Yan filtre
    secili_elementler = st.multiselect(
        "Elemente Göre Filtrele:",
        options=["Ateş", "Toprak", "Hava", "Su"],
        default=["Ateş", "Toprak", "Hava", "Su"]
    )
    filtreli_df = df[df["Element"].isin(secili_elementler)]

    # Element Bazlı Özet Tablosu
    st.markdown("#### Elementlere Göre İstatistiksel Özet")
    element_ozet = filtreli_df.groupby("Element").agg(
        Kisi_Sayisi=("Kullanici", "count"),
        Ort_Ilgi_Skoru=("Ilgi_Skoru", "mean"),
        Ilgi_Std_Sapma=("Ilgi_Skoru", "std"),
        Medyan_Okuma_Dk=("Gunluk_Okuma_Dk", "median"),
        Q3_Okuma_Dk=("Gunluk_Okuma_Dk", lambda x: x.quantile(0.75)),
        Ort_Haftalik_Spor_Dk=("Haftalik_Spor_Dk", "mean"),
        Ort_Uyku_Saati=("Uyku_Saati", "mean"),
        Ort_Sosyal_Etkinlik=("Sosyal_Etkinlik_Sayisi", "mean"),
        Ort_Stres_Skoru=("Stres_Skoru", "mean"),
        Ort_Yaraticilik_Skoru=("Yaraticilik_Skoru", "mean")
    ).round(2)
    st.dataframe(element_ozet, use_container_width=True)

    # Burç Dağılım Grafiği
    st.markdown("#### Veri Setindeki Burç Dağılımı")
    burc_sayilari = filtreli_df["Burc"].value_counts()
    st.bar_chart(burc_sayilari)

    # Ham Veri Tablosu
    with st.expander(f"Ham Veri Setini Görüntüle ({kayit_sayisi} Kayıt)"):
        st.dataframe(filtreli_df, use_container_width=True)

# ---------------------------------------------------------
# SEKME 3: 12x12 UYUM MATRİSİ VE GENEL SIRALAMA
# ---------------------------------------------------------
with sekme3:
    st.subheader("12x12 Burç Uyum Matrisi (Veri Profili Benzerliği)")
    st.dataframe(
        burc_uyum_df.style.background_gradient(cmap="YlGnBu", axis=None),
        use_container_width=True
    )

    st.subheader("Burçların Genel Ortalama Uyum Sıralaması (Kendisi Hariç)")
    st.bar_chart(ort_uyum.sort_values(ascending=False))
