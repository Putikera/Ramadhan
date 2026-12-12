# Perubahan khusus versi GitHub, dipanggil oleh migrate.py: s -> s
DOA='''<div class="istg">
<p class="istg-t">Sayyidul Istighfar</p>
<p class="istg-k">Penghulu istighfar</p>
<div class="istg-ar" lang="ar">
<span>اللَّهُمَّ أَنْتَ رَبِّي لَا إِلَهَ إِلَّا أَنْتَ</span>
<span>خَلَقْتَنِي وَأَنَا عَبْدُكَ</span>
<span>وَأَنَا عَلَى عَهْدِكَ وَوَعْدِكَ مَا اسْتَطَعْتُ</span>
<span>أَعُوذُ بِكَ مِنْ شَرِّ مَا صَنَعْتُ</span>
<span>أَبُوءُ لَكَ بِنِعْمَتِكَ عَلَيَّ وَأَبُوءُ لَكَ بِذَنْبِي</span>
<span>فَاغْفِرْ لِي فَإِنَّهُ لَا يَغْفِرُ الذُّنُوبَ إِلَّا أَنْتَ</span>
</div>
<p class="istg-id">“Ya Allah, Engkau adalah Tuhanku. Tidak ada Tuhan yang berhak disembah selain Engkau. Engkaulah yang menciptakanku, dan aku adalah hamba-Mu. Aku berada di atas perjanjian dan janji-Mu semampuku. Aku berlindung kepada-Mu dari keburukan apa yang telah aku perbuat. Aku mengakui nikmat-Mu kepadaku dan aku mengakui dosaku. Maka ampunilah aku, karena sesungguhnya tidak ada yang mengampuni dosa-dosa selain Engkau.”</p>
<p class="istg-f">Siapa yang membacanya di siang hari dengan yakin lalu wafat sebelum sore, ia termasuk penghuni surga. Begitu pula bila dibaca di malam hari lalu wafat sebelum pagi. (HR. Al-Bukhari no. 6306, dari Syaddad bin Aus r.a.)</p>
</div>'''
def apply(s):
    def r(old,new):
        nonlocal s
        assert s.count(old)==1,('anchor',old[:60]); s=s.replace(old,new)
    # halaman pembuka selalu muncul (pilihan terakhir tetap dipakai untuk warna)
    r('document.documentElement.setAttribute("data-g",g);document.documentElement.setAttribute("data-seen","1")',
      'document.documentElement.setAttribute("data-g",g)')
    r('data-pick="ikhwan">Ikhwan 🌙</button></div>','data-pick="ikhwan">Ikhwan 🌙</button></div>\n'+DOA)
    r('<link rel="stylesheet" href="hp.css">','<link rel="stylesheet" href="hp.css">\n<link rel="stylesheet" href="tambahan.css">')
    return s
