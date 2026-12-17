import os
from app import create_app, db

app = create_app()

#Uygulama ayağa kalkmadan önce veritabanı tablolarını oluşturur.
with app.app_context():
    db.create_all()

if __name__ == '__main__':
    # Sunucumuzu başlatıyoruz (host='0.0.0.0' diyerek diğer cihazlardan da girilebilmesini sağladık)
    hata_ayiklama = os.environ.get('FLASK_DEBUG') == '1'
    # Hata ayıklayıcı ağdan erişilirse uzaktan kod çalıştırmaya izin verir
    app.run(debug=hata_ayiklama, host='127.0.0.1' if hata_ayiklama else '0.0.0.0')