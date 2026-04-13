from flask import Flask
import random

app = Flask(__name__)

facts_list = [
    "Elon Musk, sosyal ağların içeriği görüntülemek için mümkün olduğunca fazla zaman harcamamız için bizi platformun içinde tutmak üzere tasarlandığını iddia ediyor.",
    "2018 yılında yapılan bir araştırmaya göre 18-34 yaş arası kişilerin %50'den fazlası akıllı telefonlarına bağımlı olduğunu düşünüyor.",
    "Sosyal ağların olumlu ve olumsuz yanları var ve bu platformları kullanırken her ikisinin de farkında olmalıyız.",
    "Teknoloji bağımlılığı çalışması, modern bilimsel araştırmanın en alakalı alanlarından biridir."
]

@app.route("/")
def hello_world():
    return '''
        <h1>Selam!</h1>
        <p>Rastgele bir bilgi için aşagıya tıkla! :D.</p>
        <a href="/bilgi">Rastgele Teknoloji Bilgisi Oku</a>
    '''

@app.route("/bilgi")
def facts():
    secilen_bilgi = random.choice(facts_list)
    return f'''
        <h1>İlginç Bir Bilgi:</h1>
        <p>{secilen_bilgi}</p>
        <a href="/">Ana Sayfaya Geri Dön</a>
    '''

if __name__ == "__main__":
    app.run(debug=True)
