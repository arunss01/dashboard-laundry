from pathlib import Path

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st
import streamlit.components.v1 as components


st.set_page_config(
    page_title="BI Zakkina Laundry Coin",
    page_icon="🧺",
    layout="wide",
    initial_sidebar_state="auto",
)

NAVY = "#072A5E"
BLUE = "#1565C0"
SKY = "#64C8F5"
PALE = "#DCEEFF"
MINT = "#21A67A"
AMBER = "#D98413"
RED = "#C64B51"
WEEKDAYS = ["Senin", "Selasa", "Rabu", "Kamis", "Jumat", "Sabtu", "Minggu"]
MONTHS = {
    1: "Januari", 2: "Februari", 3: "Maret", 4: "April", 5: "Mei", 6: "Juni",
    7: "Juli", 8: "Agustus", 9: "September", 10: "Oktober", 11: "November", 12: "Desember",
}
STATUS_LABEL = {"LUNAS": "Lunas", "BELUM BAYAR": "Belum Bayar"}
STATUS_COLORS = {"Lunas": BLUE, "Belum Bayar": SKY}

DW_PATH = (
    Path(__file__).resolve().parent
    / "data"
    / "Data_Warehouse_Gabungan_Juli-September_2026.xlsx"
)
CUSTOMER_PICKER = components.declare_component(
    "customer_picker", path=str(Path(__file__).resolve().parent / "customer_picker")
)

st.markdown(
    """<style>
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;600;800&display=swap');
    html, body, .stApp, input, button {font-family:'Plus Jakarta Sans',sans-serif;}
    .stApp {background:linear-gradient(165deg,#F4FAFF,#DCEEFF 50%,#BBDCFB); color:#072A5E;}
    header[data-testid="stHeader"] {background:transparent;}
    .block-container {padding-top:2.5rem; max-width:1300px;}
    [data-testid="stSidebar"] {background:linear-gradient(180deg,#FFFFFF,#CFE6FF); border-right:1px solid #B5D6FA;}
    [data-testid="stSidebar"] *, h3 {color:#072A5E;}
    [data-testid="stSidebar"] [data-baseweb="select"] svg {color:#1565C0!important; fill:#1565C0!important; stroke:#1565C0!important;}
    [data-testid="stSidebar"] [data-baseweb="select"] [role="combobox"] {border-color:#B5C9DD!important;}
    .merek {background:linear-gradient(135deg,#072A5E,#1E88E5); border-radius:20px; padding:18px; text-align:center; margin-bottom:18px;}
    [data-testid="stSidebar"] .merek, [data-testid="stSidebar"] .merek * {color:#fff !important;}
    .merek b {font-size:1.15rem; display:block;}
    .drum {width:64px;height:64px;margin:0 auto 8px;border-radius:50%;border:7px solid #fff;
      background:radial-gradient(circle at 35% 35%,#E1F5FE 0 15%,#4FC3F7 16% 55%,#1565C0);}
    .hero {position:relative; overflow:hidden; border-radius:28px; padding:32px 36px; margin-bottom:18px;
      background:linear-gradient(115deg,#06204A,#1565C0 60%,#4FC3F7);}
    .hero * {color:#fff !important; position:relative; z-index:1;}
    .hero .angka {font-size:3rem; font-weight:800; line-height:1.2;}
    .hero i {position:absolute; border-radius:50%; background:rgba(255,255,255,.14); border:2px solid rgba(255,255,255,.35);}
    .hero-content {max-width:64%; overflow-wrap:anywhere;}
    .kartu-baris {display:grid; grid-template-columns:repeat(4,minmax(0,1fr)); gap:14px; margin-bottom:22px; align-items:stretch;}
    .kartu {background:#fff; border-radius:18px; padding:17px 18px; border-bottom:5px solid #1E88E5;
      min-width:0; min-height:112px; display:flex; flex-direction:column; justify-content:space-between;}
    .kartu span {display:block; color:#315577; font-size:.88rem; margin-bottom:10px; line-height:1.35;}
    .kartu b {display:block; font-size:clamp(1.12rem,1.55vw,1.45rem); line-height:1.2; font-weight:800;
      color:#072A5E; overflow-wrap:anywhere;}
    .jelas {background:linear-gradient(110deg,#0B3A7E,#1976D2); color:#fff; border-radius:0 0 20px 20px;
      padding:16px 22px; margin:-1rem 0 28px; line-height:1.6;}
    .jelas * {color:#fff !important;}
    .section-note {background:#EFF7FF; border-left:5px solid #1E88E5; border-radius:10px;
      padding:14px 18px; color:#24486D; font-size:.9rem; margin:8px 0 20px;}
    .customer-focus {background:#FFF7DB; border-left:6px solid #E8AB26; border-radius:12px;
      padding:13px 18px; color:#664B0D; font-weight:700; margin:-3px 0 18px;}
    .decision {background:#fff; border-left:6px solid #1E88E5; border-radius:14px; padding:18px 21px;
      margin:12px 0; box-shadow:0 6px 18px rgba(7,42,94,.08);}
    .decision b {color:#072A5E;}
    .decision p {color:#315577; margin:.45rem 0 0;}
    div[data-testid="stPlotlyChart"] {background:#fff; border-radius:20px 20px 0 0; overflow:hidden;}
    button[data-baseweb="tab"] {background:#fff; border-radius:30px; padding:6px 22px; margin-right:6px;}
    button[data-baseweb="tab"][aria-selected="true"] {background:#BBDEFB;}
    @media (max-width:1050px) {
      .kartu-baris {grid-template-columns:repeat(2,minmax(0,1fr)); gap:10px;}
      .kartu {min-height:100px; padding:14px 15px;}
      .kartu b {font-size:clamp(1.05rem,3.2vw,1.35rem);}
    }
    @media (max-width:700px) {
      .block-container {padding:1rem .8rem 2rem!important;}
      .hero {padding:22px 20px; border-radius:20px;}
      .hero-content {max-width:100%;}
      .hero .angka {font-size:clamp(1.8rem,8vw,2.6rem); overflow-wrap:anywhere;}
      .hero i {opacity:.55;}
      .section-note,.customer-focus,.decision {padding:12px 14px;}
      [data-testid="stTabs"] [role="tablist"] {max-width:100%; overflow-x:auto; flex-wrap:nowrap; scrollbar-width:thin;}
      [data-testid="stTabs"] button[role="tab"] {flex:0 0 auto; white-space:nowrap; padding:7px 13px;}
      div[data-testid="stPlotlyChart"] {border-radius:14px 14px 0 0;}
      [data-testid="stDataFrame"] {max-width:100%; overflow-x:auto;}
    }
    </style>""",
    unsafe_allow_html=True,
)


def rupiah(value):
    return "Rp " + f"{float(value):,.0f}".replace(",", ".")


def format_period(period):
    return f"{MONTHS[period.month]} {period.year}"


def excel_date(values):
    """Excel COM wrote calendar dates as serial numbers in the combined workbook."""
    if pd.api.types.is_numeric_dtype(values):
        return pd.to_datetime(values, unit="D", origin="1899-12-30", errors="coerce")
    return pd.to_datetime(values, errors="coerce")


@st.cache_data(show_spinner="Memuat data warehouse gabungan...")
def load_warehouse(path, modified_ns):
    facts = pd.read_excel(path, sheet_name="Tabel_Fakta", header=6)
    customers = pd.read_excel(path, sheet_name="dimensi_customer", header=6)
    dates = pd.read_excel(path, sheet_name="dimensi_tanggal", header=6)
    statuses = pd.read_excel(path, sheet_name="dimensi_status_pembayaran", header=6)
    outlets = pd.read_excel(path, sheet_name="dimensi_outlet", header=6)

    facts = facts.dropna(subset=["invoice_key"]).copy()
    for key in ["invoice_key", "tanggal_key", "customer_key", "outlet_key", "status_key"]:
        facts[key] = pd.to_numeric(facts[key], errors="coerce").astype("Int64")
    customers = customers.dropna(subset=["customer_id"]).copy()
    # customer_key in the fact is the 1-based row order used by the warehouse load.
    customers["customer_key"] = range(1, len(customers) + 1)
    dates = dates.dropna(subset=["tanggal_key"]).copy()
    dates["tanggal_key"] = pd.to_numeric(dates["tanggal_key"], errors="coerce").astype("Int64")
    dates["tanggal"] = excel_date(dates["tanggal"])
    statuses["status_key"] = pd.to_numeric(statuses["status_key"], errors="coerce").astype("Int64")
    outlets["outlet_key"] = range(1, len(outlets) + 1)

    data = facts.merge(
        dates[["tanggal_key", "tanggal"]], on="tanggal_key", how="left", validate="many_to_one"
    )
    data = data.merge(
        customers[["customer_key", "customer_id", "nama_customer"]],
        on="customer_key", how="left", validate="many_to_one",
    )
    data = data.merge(
        statuses[["status_key", "nama_status"]], on="status_key", how="left", validate="many_to_one"
    )
    data = data.merge(
        outlets[["outlet_key", "nama_outlet"]], on="outlet_key", how="left", validate="many_to_one"
    )
    data["Tanggal"] = pd.to_datetime(data["tanggal"], errors="coerce")
    data["Customer"] = data["nama_customer"].fillna("Customer tidak diketahui").astype(str)
    data["Status"] = data["nama_status"].astype(str).str.strip().str.upper()
    data["Pembayaran"] = data["Status"].map(STATUS_LABEL).fillna(data["Status"].str.title())
    data["Outlet"] = data["nama_outlet"].fillna("Outlet tidak diketahui").astype(str)
    data["No_Invoice"] = data["invoice_key"].map(lambda v: f"TRX/{int(v):09d}")
    data["Periode"] = data["Tanggal"].dt.to_period("M")
    for column in ["subtotal", "diskon", "total", "jumlah_transaksi", "omset_lunas", "omset_belum_bayar"]:
        data[column] = pd.to_numeric(data[column], errors="coerce").fillna(0)
    return data.sort_values(["Tanggal", "No_Invoice"]).reset_index(drop=True)


def chart_layout(fig, title, height=390, explanation=None):
    fig.update_layout(
        title=dict(text=title, x=0.025, font=dict(size=18, color=NAVY)),
        height=height,
        paper_bgcolor="white",
        plot_bgcolor="white",
        font=dict(color=NAVY, family="Plus Jakarta Sans, sans-serif"),
        margin=dict(l=20, r=20, t=62, b=24),
        legend=dict(orientation="h", y=1.03, yanchor="bottom", x=1, xanchor="right", title_text=""),
    )
    fig.update_yaxes(automargin=True, gridcolor="#E5EDF6", zerolinecolor="#E5EDF6")
    fig.update_xaxes(automargin=True, gridcolor="#F0F4F9")
    st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})
    if explanation:
        st.markdown(f'<div class="jelas">{explanation}</div>', unsafe_allow_html=True)


def metric_card(label, value):
    return f'<div class="kartu"><span>{label}</span><b>{value}</b></div>'


def selected_calendar(periods):
    if not periods:
        return pd.DatetimeIndex([])
    days = []
    for period in periods:
        days.extend(pd.date_range(period.start_time.normalize(), period.end_time.normalize(), freq="D"))
    return pd.DatetimeIndex(sorted(set(days)))


with st.sidebar:
    st.markdown(
        '<div class="merek"><div class="drum"></div><b>Zakkina 2</b>Laundry Coin</div>',
        unsafe_allow_html=True,
    )
    st.markdown("### Filter analisis")

if not DW_PATH.exists():
    st.error("Data transaksi belum tersedia.")
    st.stop()

data = load_warehouse(str(DW_PATH), DW_PATH.stat().st_mtime_ns)
periods = sorted(data["Periode"].dropna().unique())
if not periods:
    st.error("Belum ada periode transaksi untuk dipilih.")
    st.stop()

period_signature = "_".join(str(period).replace("-", "") for period in periods)
period_widget_key = f"period_range_{period_signature}"

customer_records = data[["customer_id", "Customer", "Periode"]].drop_duplicates("customer_id")
customer_labels = {
    str(row.customer_id): f"{row.Customer} · {MONTHS[row.Periode.month][:3]} {row.Periode.year}"
    for row in customer_records.itertuples(index=False)
}
if "selected_customer_ids" not in st.session_state:
    st.session_state["selected_customer_ids"] = []

with st.sidebar:
    start_period, end_period = st.select_slider(
        "Rentang periode",
        options=periods,
        value=(periods[0], periods[-1]),
        format_func=format_period,
        key=period_widget_key,
    )
    selected_periods = [period for period in periods if start_period <= period <= end_period]
    selected_status = st.selectbox("Status pembayaran", ["Semua", "Lunas", "Belum Bayar"])
    st.markdown("### Customer")
    available = customer_records[customer_records["Periode"].isin(selected_periods)]
    selected_ids = CUSTOMER_PICKER(
        customers=[
            {"id": str(row.customer_id), "name": str(row.Customer),
             "period": f"{MONTHS[row.Periode.month][:3]} {row.Periode.year}"}
            for row in customer_records.itertuples(index=False)
        ],
        available_ids=[str(customer_id) for customer_id in available["customer_id"].unique()],
        selected=[str(customer_id) for customer_id in st.session_state["selected_customer_ids"]],
        key="customer_picker",
        default=None,
    )
    if selected_ids is not None:
        st.session_state["selected_customer_ids"] = selected_ids
    selected_ids = st.session_state["selected_customer_ids"]

filtered = data[data["Periode"].isin(selected_periods)].copy()
if selected_status != "Semua":
    filtered = filtered[filtered["Pembayaran"] == selected_status]
if selected_ids:
    filtered = filtered[filtered["customer_id"].astype(str).isin(selected_ids)]

if filtered.empty:
    st.markdown(
        '<div class="hero"><div class="angka">Belum ada transaksi</div>'
        '<div>Sesuaikan rentang periode atau pilihan customer.</div></div>',
        unsafe_allow_html=True,
    )
    st.stop()

active_periods = sorted(filtered["Periode"].dropna().unique())
total_revenue = filtered["total"].sum()
paid_revenue = filtered.loc[filtered["Pembayaran"] == "Lunas", "total"].sum()
unpaid = filtered.loc[filtered["Pembayaran"] == "Belum Bayar", "total"].sum()
transaction_count = int(filtered["jumlah_transaksi"].sum())
average_transaction = total_revenue / transaction_count if transaction_count else 0
period_text = f"{filtered['Tanggal'].min():%d %b %Y} – {filtered['Tanggal'].max():%d %b %Y}"
periods_are_contiguous = all(
    later.ordinal == earlier.ordinal + 1 for earlier, later in zip(active_periods, active_periods[1:])
)
if periods_are_contiguous and len(active_periods) > 1:
    period_filter_text = f"{format_period(active_periods[0])} – {format_period(active_periods[-1])}"
else:
    period_filter_text = ", ".join(format_period(p) for p in active_periods)
selected_labels = [customer_labels[customer_id] for customer_id in selected_ids if customer_id in customer_labels]
if len(selected_labels) > 3:
    customer_focus_text = ", ".join(selected_labels[:3]) + f" dan {len(selected_labels)-3} lainnya"
else:
    customer_focus_text = ", ".join(selected_labels)
gelembung = "".join(
    f'<i style="width:{size}px;height:{size}px;right:{right}px;top:{top}px"></i>'
    for size, right, top in [(150, -30, -40), (80, 150, 80), (44, 260, 20), (26, 330, 110)]
)

st.markdown(
    f'<div class="hero">{gelembung}<div class="hero-content"><div>RINGKASAN PENJUALAN · {period_filter_text}</div>'
    f'<div class="angka">{rupiah(total_revenue)}</div>'
    f'<div>Lunas + belum bayar &nbsp;·&nbsp; {period_text}</div>'
    f'<div>{transaction_count:,} transaksi</div></div></div>',
    unsafe_allow_html=True,
)

if selected_labels:
    st.markdown(
        f'<div class="customer-focus">ANALISIS CUSTOMER: {customer_focus_text}</div>',
        unsafe_allow_html=True,
    )

cards = [
    metric_card("Pendapatan lunas", rupiah(paid_revenue)),
    metric_card("Belum dibayar", rupiah(unpaid)),
    metric_card("Jumlah transaksi", f"{transaction_count:,}".replace(",", ".")),
    metric_card("Rata-rata per transaksi", rupiah(average_transaction)),
]
st.markdown('<div class="kartu-baris">' + "".join(cards) + "</div>", unsafe_allow_html=True)

tab_summary, tab_demand, tab_customers, tab_dss, tab_transactions = st.tabs(
    ["Ikhtisar", "Pola Permintaan", "Customer", "Rekomendasi DSS", "Transaksi"]
)

with tab_summary:
    daily = filtered.groupby("Tanggal")["total"].sum()
    calendar = selected_calendar(active_periods)
    daily = daily.reindex(calendar, fill_value=0)
    smooth = daily.rolling(7, min_periods=1).mean()
    fig = go.Figure()
    fig.add_bar(x=daily.index, y=daily.values, name="Nilai transaksi", marker_color=SKY)
    fig.add_scatter(x=smooth.index, y=smooth.values, name="Rata-rata bergerak 7 hari",
                    mode="lines", line=dict(color=NAVY, width=3))
    fig.update_yaxes(title="Rupiah", tickprefix="Rp ", tickformat="~s")
    peak_date = daily.idxmax()
    low_date = daily.idxmin()
    chart_layout(
        fig,
        "Tren nilai transaksi harian",
        explanation=(
            f"Nilai transaksi tertinggi tercatat pada <b>{peak_date:%d/%m/%Y}</b> "
            f"({rupiah(daily.max())}). Garis gelap menunjukkan rata-rata bergerak tujuh hari."
        ),
    )

    monthly = filtered.groupby(["Periode", "Pembayaran"], observed=True)["total"].sum().reset_index()
    monthly["Bulan"] = monthly["Periode"].map(format_period)
    month_order = [format_period(p) for p in active_periods]
    fig = px.bar(monthly, x="Bulan", y="total", color="Pembayaran", barmode="stack",
                 color_discrete_map=STATUS_COLORS, category_orders={"Bulan": month_order})
    fig.update_xaxes(title="")
    fig.update_yaxes(title="Rupiah", tickprefix="Rp ", tickformat="~s")
    month_totals = filtered.groupby("Periode")["total"].sum()
    chart_layout(
        fig,
        "Nilai transaksi per bulan dan status pembayaran",
        explanation=(
            f"Bulan dengan nilai transaksi terbesar adalah <b>{format_period(month_totals.idxmax())}</b> "
            f"({rupiah(month_totals.max())}). Warna membedakan transaksi lunas dan belum bayar."
        ),
    )

with tab_demand:
    calendar = selected_calendar(active_periods)
    daily_count = filtered.groupby("Tanggal")["jumlah_transaksi"].sum().reindex(calendar, fill_value=0)
    weekday_counts = pd.DataFrame({"Tanggal": calendar, "Transaksi": daily_count.values})
    weekday_counts["Hari"] = weekday_counts["Tanggal"].dt.day_of_week
    weekday_counts["Minggu"] = weekday_counts["Tanggal"] - pd.to_timedelta(weekday_counts["Hari"], unit="D")
    heat = weekday_counts.pivot(index="Hari", columns="Minggu", values="Transaksi").reindex(range(7), fill_value=0)
    fig = go.Figure(go.Heatmap(
        z=heat.values,
        x=[f"{d:%d/%m}" for d in heat.columns],
        y=WEEKDAYS,
        xgap=4,
        ygap=4,
        colorscale=[[0, "#F0F6FD"], [0.45, "#85C7EF"], [1, NAVY]],
        colorbar=dict(title="Transaksi"),
        hovertemplate="Minggu mulai %{x}<br>%{y}: %{z} transaksi<extra></extra>",
    ))
    fig.update_yaxes(autorange="reversed")
    fig.update_xaxes(type="category", title="Tanggal Senin pada minggu")
    chart_layout(
        fig,
        "Kalender jumlah transaksi",
        430,
        "Setiap kotak mewakili satu hari. Warna yang lebih gelap berarti jumlah nota lebih banyak; "
        "tanggal tanpa transaksi tetap ditampilkan sebagai nol.",
    )

    avg_by_day = weekday_counts.groupby("Hari")["Transaksi"].mean().reindex(range(7), fill_value=0)
    fig = go.Figure(go.Bar(
        x=WEEKDAYS,
        y=avg_by_day.values,
        marker_color=[BLUE if day < 5 else SKY for day in range(7)],
        hovertemplate="%{x}<br>Rata-rata %{y:.2f} transaksi per hari<extra></extra>",
    ))
    fig.update_yaxes(title="Rata-rata transaksi per tanggal")
    chart_layout(
        fig,
        "Rata-rata jumlah transaksi menurut hari",
        explanation=(
            f"Hari dengan rata-rata transaksi tertinggi adalah <b>{WEEKDAYS[int(avg_by_day.idxmax())]}</b> "
            f"({avg_by_day.max():.2f} transaksi per tanggal). Perbandingan ini menghitung hari tanpa transaksi."
        ),
    )

    weekday_avg = weekday_counts.loc[weekday_counts["Hari"] < 5, "Transaksi"].mean()
    weekend_avg = weekday_counts.loc[weekday_counts["Hari"] >= 5, "Transaksi"].mean()
    st.markdown(
        '<div class="section-note"><b>Akhir pekan:</b> '
        f'{weekend_avg:.2f} transaksi per hari, dibanding {weekday_avg:.2f} pada hari kerja.</div>',
        unsafe_allow_html=True,
    )

with tab_customers:
    customer_summary = (
        filtered.groupby("Customer", dropna=False)
        .agg(nilai_transaksi=("total", "sum"), jumlah_transaksi=("jumlah_transaksi", "sum"))
        .sort_values("nilai_transaksi", ascending=False)
    )
    if not selected_ids:
        customer_summary = customer_summary.head(10)
    customer_summary = customer_summary.reset_index()
    fig = px.bar(customer_summary.sort_values("nilai_transaksi"), x="nilai_transaksi", y="Customer",
                 orientation="h", color_discrete_sequence=[NAVY])
    fig.update_traces(hovertemplate="%{y}<br>Nilai transaksi: Rp %{x:,.0f}<extra></extra>")
    fig.update_xaxes(title="Nilai transaksi", tickprefix="Rp ", tickformat="~s")
    fig.update_yaxes(title="")
    chart_title = "Perbandingan customer terpilih" if selected_ids else "10 customer dengan nilai transaksi terbesar"
    chart_layout(fig, chart_title, 450)

    transaction_summary = customer_summary.sort_values("jumlah_transaksi", ascending=False)
    if not selected_ids:
        transaction_summary = transaction_summary.head(10)
    transaction_summary = transaction_summary.sort_values("jumlah_transaksi").copy()
    transaction_fig = px.bar(
        transaction_summary, x="jumlah_transaksi", y="Customer", orientation="h",
        color_discrete_sequence=[SKY],
    )
    transaction_fig.update_traces(hovertemplate="%{y}<br>Jumlah transaksi: %{x:,.0f}<extra></extra>")
    transaction_fig.update_xaxes(title="Jumlah transaksi", tickformat=",d")
    transaction_fig.update_yaxes(title="")
    transaction_title = "Jumlah transaksi customer pilihan" if selected_ids else "10 customer dengan jumlah transaksi terbanyak"
    chart_layout(transaction_fig, transaction_title, 450)
    shown_total = customer_summary["nilai_transaksi"].sum()
    share = shown_total / total_revenue if total_revenue else 0
    customer_summary_label = "Customer pilihan" if selected_ids else "10 customer teratas"
    st.markdown(
        f'<div class="section-note">{customer_summary_label} pada filter ini menyumbang '
        f'<b>{share:.1%}</b> dari nilai transaksi yang ditampilkan.</div>',
        unsafe_allow_html=True,
    )
    if not selected_ids:
        st.caption("Customer dengan nama yang sama diringkas bersama.")

with tab_dss:
    st.subheader("Saran untuk pemilik")

    if unpaid > 0:
        unpaid_count = int(filtered.loc[filtered["Pembayaran"] == "Belum Bayar", "jumlah_transaksi"].sum())
        st.markdown(
            f'<div class="decision"><b style="color:{AMBER}">Perlu tindak lanjut pembayaran</b>'
            f'<p>Ada {unpaid_count:,} transaksi belum dibayar senilai <b>{rupiah(unpaid)}</b>. '
            'Periksa daftar nota dan cocokkan dengan catatan pembayaran sebelum penagihan.</p></div>',
            unsafe_allow_html=True,
        )
    else:
        st.markdown(
            f'<div class="decision"><b style="color:{MINT}">Tidak ada saldo belum dibayar pada filter ini</b>'
            '<p>Pertahankan pencocokan status pembayaran dengan catatan transaksi.</p></div>',
            unsafe_allow_html=True,
        )

    calendar = selected_calendar(active_periods)
    daily_counts = filtered.groupby("Tanggal")["jumlah_transaksi"].sum().reindex(calendar, fill_value=0)
    day_index = pd.Series(calendar.day_of_week, index=calendar)
    workday_mean = daily_counts[day_index < 5].mean() if (day_index < 5).any() else 0
    weekend_mean = daily_counts[day_index >= 5].mean() if (day_index >= 5).any() else 0
    weekend_ratio = weekend_mean / workday_mean if workday_mean else 0
    if workday_mean and weekend_ratio < 1:
        recommendation = (
            f"Rata-rata transaksi akhir pekan lebih rendah ({weekend_mean:.2f}) daripada hari kerja "
            f"({workday_mean:.2f} transaksi/hari). Tinjau pola ini bersama pemilik saat membahas jadwal karyawan; "
            "jangan tetapkan hari libur hanya dari jumlah nota."
        )
        decision_color = BLUE
    elif workday_mean:
        recommendation = (
            f"Jumlah transaksi akhir pekan tidak lebih rendah ({weekend_mean:.2f}) daripada hari kerja "
            f"({workday_mean:.2f} transaksi/hari). Jangan mengasumsikan akhir pekan sepi; tinjau kebutuhan jadwal "
            "bersama data shift dan beban layanan ketika data tersebut tersedia."
        )
        decision_color = BLUE
    else:
        recommendation = "Belum cukup data transaksi pada periode terpilih untuk membandingkan akhir pekan dan hari kerja."
        decision_color = AMBER
    st.markdown(
        f'<div class="decision"><b style="color:{decision_color}">Tinjau pola akhir pekan</b>'
        f'<p>{recommendation}</p></div>',
        unsafe_allow_html=True,
    )
with tab_transactions:
    visible_columns = ["No_Invoice", "Tanggal", "Customer", "Outlet", "subtotal", "diskon", "total", "Pembayaran"]
    table = filtered[visible_columns].rename(columns={
        "subtotal": "Subtotal", "diskon": "Diskon", "total": "Total",
    }).sort_values("Tanggal", ascending=False)
    st.dataframe(
        table,
        hide_index=True,
        use_container_width=True,
        height=520,
        column_config={
            "Tanggal": st.column_config.DateColumn(format="DD/MM/YYYY"),
            "Subtotal": st.column_config.NumberColumn(format="Rp %.0f"),
            "Diskon": st.column_config.NumberColumn(format="Rp %.0f"),
            "Total": st.column_config.NumberColumn(format="Rp %.0f"),
        },
    )
    st.download_button(
        "Unduh transaksi terfilter (CSV)",
        table.to_csv(index=False).encode("utf-8-sig"),
        file_name="transaksi_zakkina_terfilter.csv",
        mime="text/csv",
    )
