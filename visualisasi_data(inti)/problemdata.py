# file berikut berisikan library atau tools yang saya gunakan
import pandas as pd
# nump sebagai tools untuk nomor nomor numeric python
import numpy as np
# menggunakan tools matplotib karena open source dam gratis
import matplotlib.pyplot as plt 

# memuat data set yang ada di dalam folder data 
df = pd.read_csv('data/gym_member_exercise_tracking.csv')
# variable penampung perintah menghapus data yang kosong dropna() serta menghapus data yang duplikat drop_duplicates() mengapa demikian agar data yang kami analisis bersih
df_clean = df.dropna().drop_duplicates().copy()

# segementasi atau pembahasan berdasarkan usia di tampung dengan variable bins_usia yang di dalam nya
# terdapat data yang ingin di bahas dalam bentuk array
berdasarkan_usia = [17, 19, 25, 35, 45,65]
# memberikan label berdasarkan rentang analisis usia
label_usia = ['<20th', '20-25th', '25-35th', '35-45th', '45-65th']
# untuk mengubah kolom 'Age' menjadi kategori teks berdasarkan variable berdasarkan_usia dan label_usia
df_clean('Rentang_usia') = pd.cut(df_clean['Age'], bins=berdasarkan_usia, labels=label_usia)\
# untuk menggabungkan teks usia dan gender menjadi satu
df_clean('Segmen_Demografi') = df_clean['Rentang_Usia'].astype(str) + '('+df_clean['Gender'] +')'
# analogi level dan kemampuan berdasarkan anga 1-3
map_level = {
    1 : '1. Pemula',
    2 : '2. Menengah ',
    3 : '3. Mahir'
}
# menguba column experience level menjadi level pengalaman dan mengambil analogi map_level
df_clean['Level_Pengalaman'] = df_clean['Experience_Level'].map(map.level)
# menghitung total jam latihan perminggu dengan mengalikan column frequensi dengan column session duration dengan di bungkus variable Total_Jam_Mingguan
df_clean['Total_Jam_Mingguan'] = df.clean['Workout_Frequency (days/week)'] * df_clean['Session_Duration (hours)']

print("[1] Jumlah Pesreta Berdasrkan kelompok jenis olahraga, Usia dan gender")
# membuat tabel dengan menyatukan renatng usia, gender serta type atau jenis workout dan kegiatan yang ada di dalem dataset
tabel_demografi = pd.crosstab([df_clean['Rentang_Usia'], df_clean['Gender']], df_clean['Workout_Type'])

print("[2] Rata rata jam pengunaan fasilitas perminggu")
# mengelompokan data workout type serta data expereince yang di ubah menjadi Level_pengalaman serta menghitung rata ratanya dalam matematis numeric python 
rata_jam = df_clean.groupby(['Workout_type','Level_Pengalaman'])['Total_Jam_Mingguan'].mean().unstack()
print(rata_jam.round(2))

