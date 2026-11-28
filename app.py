
from flask import Flask, render_template, request, jsonify

app = Flask(__name__)


@app.route('/')
def index():
    """Главная страница сайта"""
    return render_template('index.html')


@app.route('/apply', methods=['POST'])
def apply():
    """Обработка заявки на пробную тренировку"""
    data = request.get_json() if request.is_json else request.form
    
    name = data.get('name', '').strip()
    phone = data.get('phone', '').strip()
    
    # Валидация
    if not name or not phone:
        return jsonify({
            'success': False,
            'message': 'Пожалуйста, заполните все поля'
        }), 400
    
    # Вывод заявки в консоль
    print("\n" + "=" * 50)
    print("🔥 НОВАЯ ЗАЯВКА 🔥")
    print("=" * 50)
    print(f"👤 Имя:    {name}")
    print(f"📞 Телефон: {phone}")
    print("=" * 50 + "\n")
    
    return jsonify({
        'success': True,
        'message': f'{name}, спасибо! Мы свяжемся с вами в ближайшее время.'
    })


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)