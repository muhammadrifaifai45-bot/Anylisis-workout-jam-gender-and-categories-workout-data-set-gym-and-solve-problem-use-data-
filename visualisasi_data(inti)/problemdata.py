# file berikut berisikan library atau tools yang saya gunakan
import pandas as pd
# nump sebagai tools untuk nomor nomor numeric python
import numpy as np
# menggunakan tools matplotib karena open source dam gratis
import matplotlib.pyplot as plt 

# memuat data set yang ada di dalam folder data 
df = pd.read_csv('data/gym_members_exercise_tracking.csv')
# variable penampung perintah menghapus data yang kosong dropna() serta menghapus data yang duplikat drop_duplicates() mengapa demikian agar data yang kami analisis bersih
df_clean = df.dropna().drop_duplicates().copy()

# segementasi atau pembahasan berdasarkan usia di tampung dengan variable bins_usia yang di dalam nya
# terdapat data yang ingin di bahas dalam bentuk array
berdasarkan_usia = [17, 19, 25, 35, 45,65]
# memberikan label berdasarkan rentang analisis usia
label_usia = ['<20th', '20-25th', '26-35th', '36-45th']
# untuk mengubah kolom 'Age' menjadi kategori teks berdasarkan variable berdasarkan_usia dan label_usia
df_clean['Rentang_Usia'] = pd.cut(df_clean['Age'], bins=berdasarkan_usia, labels=label_usia)
# untuk menggabungkan teks usia dan gender menjadi satu
df_clean['Segmen_Demografi'] = df_clean['Rentang_Usia'].astype(str) + ' (' + df_clean['Gender'] + ')'
# analogi level dan kemampuan berdasarkan anga 1-3
map_level = {
    1 : '1. Pemula',
    2 : '2. Menengah ',
    3 : '3. Mahir'
}
# menguba column experience level menjadi level pengalaman dan mengambil analogi map_level
df_clean['Level_Pengalaman'] = df_clean['Experience_Level'].map(map.level)
# menghitung total jam latihan perminggu dengan mengalikan column frequensi dengan column session duration dengan di bungkus variable Total_Jam_Mingguan
df_clean['Total_Jam_Mingguan'] = df_clean['Workout_Frequency (days/week)'] * df_clean['Session_Duration (hours)']

print("[1] Jumlah Pesreta Berdasrkan kelompok jenis olahraga, Usia dan gender")
# membuat tabel dengan menyatukan renatng usia, gender serta type atau jenis workout dan kegiatan yang ada di dalem dataset
tabel_demografi = pd.crosstab([df_clean['Rentang_Usia'], df_clean['Gender']], df_clean['Workout_Type'])
print(tabel_demografi)

print("[2] Rata rata jam pengunaan fasilitas perminggu")
# mengelompokan data workout type serta data expereince yang di ubah menjadi Level_pengalaman serta menghitung rata ratanya dalam matematis numeric python 
rata_jam = df_clean.groupby(['Workout_Type','Level_Pengalaman'])['Total_Jam_Mingguan'].mean().unstack()
print(rata_jam.round(2))

# mengatur tema untuk tampial ui dnegan garis grid putih
plt.style.use('seaborn-v0_8-whitegrid')
# untuk pembagian garis di dalam kanvar agar menjadi 3 baris untuk setiap 3 bentuk
fig, axes = plt.subplots(1, 3, figsize=(21, 6.5))
# tagline judul dengan text tebal bold
fig.suptitle('Dashboard Empiris pemetaan minat dan beban penggunaan fasilitas olahraga', fontsize=15, fontweight='bold')
# filter data hanya menampilkan 3 rentang usia produktif
df_fokus =df_clean[df_clean['Rentang_Usia'].isin(['20-25th', '26-35th', '36-45th',])]
# tabel sumbu x jenis olahraga, rentang usia dan gender berbentuk batang (chart)
tabel_grup1 = pd.crosstab(df_fokus['Workout_Type'],[df_fokus['Rentang_Usia'],df_fokus['Gender']])
# variable warna
warna_grup1 = ['#3498db', '#ff7675','#2980b9','#d63031', '#1abc9c','#e84393']
tabel_grup1.plot(kind="bar", ax=axes[0], color=warna_grup1, edgecolor='black', width=0.85)

# untuk tagline/label(judul) chart satu
axes[0].set_title('1. Pemetaan Minat: Jenis OLahraga vs Usia & Gender', fontsize=11, fontweight='bold')
# untuk mengatur tagline di sumbu x atau sumbu bawah mengarah ke kanan
axes[0].set_xlabel('Jenis Aktivitas Olahraga', fontweight='bold')
# untuk mengatur tagline sumbu y yang berada di samping dan mengarah ke atas
axes[0].set_ylabel('Jumlah Peserta (Orang)', fontweight='bold')
axes[0].tick_params(axis='x', rotation=0)
# untuk title pada bagiajn paling atas di dalam chart/bingkai
axes[0].legend(title='Usia & Gender', fontsize=7.5, title_fontsize=8.5, ncol=2)
# looping agar angka menempel pas di atas setiap chart(batang)
for container in axes[0].containers:
    axes[0].bar_label(container, padding=2, fontsize=7, fontweight='bold')
    # untuk memberikan panjang +12 pada sumbu y agar batas tidak terpotong oleh bingkai chart
axes[0].set_ylim(0, tabel_grup1.values.max() + 12)

#chart 2 berbentuk Heatmap matriks (intensitas emakin tinggi semakin strong warnanya)

# axes [1] karena ini merupakan chart ke 2 yang di mana array di mulai dari 0 bukan satu axes 0 grafik batang dan ini axes 1
im = axes[1].imshow(rata_jam.values, cmap='YlorRd', aspect='auto')
# untuk axes ini seluruh function nya sama dengan axes 0
axes[1].set_title('2. Intensitas Penggunaan Fasilitas (Total Jam/Minggu)', fontsize=11, fontweight='bold')
axes[1].set_xticks(np.arange(len(rata_jam.columns)))
axes[1].set_yticks(np.arange(len(rata_jam.index)))
axes[1].set_xticklabels(rata_jam.columns, fontweight='bold')
axes[1].set_yticklabels(rata_jam.index, fontweight='bold')




