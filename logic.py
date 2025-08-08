
# Görev 2 - İhtiyacınız olan her şeyi içe aktarın
from discord import ui, ButtonStyle

class Question:
    def __init__(self, text, answer_id, *options):
        self.__text = text
        self.__answer_id = answer_id
        self.options = options

    @property
    def text(self):
        return self.__text

    def gen_buttons(self):
        # Görev 3 - Dahili klavyeyi oluşturmak için bir metot oluşturun
        buttons = []
        for index, option in enumerate(self.options):
            if index == self.__answer_id:
                buttons.append(ui.Button(label=option, style=ButtonStyle.primary, custom_id=f'correct_{index}'))
            else:
                buttons.append(ui.Button(label=option, style=ButtonStyle.primary, custom_id=f'wrong_{index}'))
        return buttons

# Görev 4 - Listeyi sorularınızla doldurun
quiz_questions = [
    Question("Kediler onları kimse görmediğinde ne yapar?", 1, "Uyurlar", "Espri yazarlar"),
    Question("Kediler sevgilerini nasıl ifade ederler?", 0, "Yüksek sesle mırıldanırlar", "Sevimli fotoğraflar", "havlar"),
    Question("Kediler hangi kitapları okumayı sever?", 3, "Kişisel gelişim kitapları", "Zaman yönetimi: Günde 18 saat uyu", "Hayatta kalma rehberi", "Mamasını kendi yap kitabı"),
    Question("Kedilerin favori video türü hangisidir?", 2, "Belgesel", "Reklam", "Kuş videoları", "Haberler"),
    Question("Kediler internette en çok neyi arar?", 1, "Balık tarifleri", "Lazer ışığı avlama taktikleri", "Kedi memleri", "Online veteriner randevusu")
]












