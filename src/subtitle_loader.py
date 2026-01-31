# =============== FONKSIYONLAR =============== #

def srt_file_checker(srt_path):
    if not srt_path.endswith(".srt"):
        raise ValueError("Lütfen dosyanin bir SRT dosyasi olduğundan emin olun.")
    else:
        return "SRT dosyasi okuma islemi basarili."
    

def parse_srt(content):
    """
    Verileri '1\n00:00:32,437 --> 00:00:36,437\nwww.titlovi.com' tarzinda bir araya getirir.

    Yani: [ altyazi sirasi / altyazinin geçtiği süre araligi / altyazi || altyazilar ]
    
    Bu şekilde 2, 3 ... n'e kadar tüm altyazilari ayirir.
    
    Geriye bir liste döndürür.
    
    :param content: Parse edilecek veri.
    """
    blocks = content.strip().split("\n\n")
    return blocks

def parse_analyst(content):
    """
    parse_srt ile parse ettigimiz veriyi, duzgun sekilde parcalara ayiriyoruz.
    
    pristine_lines: Orjinal metni tümüyle içerir.
    lines: Orjinal metnin text'lerinin birleştirilmiş halidir.
    index: Sira verisi tutulur.
    timestamp: Zaman verisi tutulur.
    text: Yazilar tutulur.

    :param content: parse_srt'den gelen content'i alir.
    """
    content = parse_srt(content)
    pristine_lines = []
    lines = []
    index = []
    timestamp = []
    text = []
    for i in content:
        a = i.split("\n")
        index.append(a[0])
        timestamp.append(a[1])
        text.append([" ".join(a[2:])])
        pristine_lines.append(a)
        if len(a) == 3:
            lines.append(a)
        elif len(a) >= 4:
            merged = [a[0], a[1], " ".join(a[2:])]
            lines.append(merged)
    return pristine_lines, lines, index, timestamp, text


# =============== SADECE DENEME ICIN =============== #
if __name__ == "__main__":
    print("test calisiyor")

