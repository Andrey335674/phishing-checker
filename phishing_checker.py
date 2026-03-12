# phishing_checker.py

a = {'0': 'o', '1': 'l', '2': 'z', '3': 'e', '4': 'a', '5': 's',
     '6': 'g', '7': 't', '8': 'b', '@': 'a', '$': 's', '!': 'i'}

def normalize(text):
    text = text.lower()
    return ''.join(a.get(ch, ch) for ch in text)

def check_url(url, trusted_domains):
    norm_url = normalize(url)
    for trusted in trusted_domains:
        norm_trusted = normalize(trusted)
        if norm_url == norm_trusted:
            if url == trusted:
                return 'trusted', trusted
            else:
                return 'phishing', trusted
    return 'unknown', None

# Список доверенных доменов (можно дополнить)
TRUSTED = [
    "yandex.ru", "mail.ru", "vk.com", "ok.ru", "gosuslugi.ru",
    "sberbank.ru", "tbank.ru", "alfaBank.ru", "vtb.ru", "psbank.ru",
    "2gis.ru", "wildberries.ru", "ozon.ru", "avito.ru", "kinopoisk.ru",
    "rutube.ru", "dzen.ru"
]